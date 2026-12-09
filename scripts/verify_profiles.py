#!/usr/bin/env python3
"""Verify the profiles in a master list, logged out.

For every row with a URL it reports:
  - result:   LIVE | NOT_FOUND | CHECK_IN_BROWSER | ERROR
  - http:     final HTTP status
  - brand:    whether the brand name appears in the page (accent- and case-insensitive)
  - link_rel: how the page links to the main website:
              dofollow | nofollow | ugc | sponsored | redirect | none | ? (not checked)
  - mismatch: where the master list disagrees with what was found

The script only reads the web and the CSV; it never edits the master list.

Usage:
    python3 scripts/verify_profiles.py master-list.csv --brand "Example Co." --website example.com
    python3 scripts/verify_profiles.py master-list.csv --brand "Example Co." --website example.com \
        --out report.md --csv report.csv --render

The CSV needs a `url` column; `no`, `platform`, `status` and `link_rel` are used when present
(see templates/master-list.csv). Standard library only; --render additionally needs the Python
`playwright` package and a Chromium it can launch.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import html
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from html.parser import HTMLParser

DEFAULT_UA = "profile-backlink-verify/1.1 (+https://github.com/quetoi86b5-ui/profile-backlink)"
MAX_BYTES = 4 * 1024 * 1024
BOT_WALL_MARKERS = (
    "cf-challenge", "challenge-platform", "just a moment...", "attention required! | cloudflare",
    "captcha", "datadome", "px-captcha", "are you a robot", "verify you are human",
    "access denied", "request blocked",
)
NOT_FOUND_MARKERS = (
    "page not found", "this page isn't available", "this page doesn't exist", "user not found",
    "profile not found", "sorry, nobody on reddit goes by that name", "404 not found",
)


# ---------------------------------------------------------------- helpers

def normalize(text: str) -> str:
    """Lowercase, strip accents (đ -> d), collapse non-alphanumerics to single spaces."""
    text = html.unescape(text).replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def host_of(url: str) -> str:
    host = urllib.parse.urlsplit(url if "//" in url else "//" + url).hostname or ""
    return host.lower().removeprefix("www.")


def host_matches(host: str, site: str) -> bool:
    host = host.lower().removeprefix("www.")
    return host == site or host.endswith("." + site)


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[str, str]] = []  # (href, rel)
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            a = dict(attrs)
            if a.get("href"):
                self.links.append((a["href"], (a.get("rel") or "").lower()))
        elif tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def classify_links(page_url: str, links: list[tuple[str, str]], site: str) -> str:
    """Return how the page links to `site`."""
    direct: list[str] = []
    redirected = False
    for href, rel in links:
        absolute = urllib.parse.urljoin(page_url, href)
        if host_matches(host_of(absolute), site):
            direct.append(rel)
            continue
        # Outbound-link wrappers such as l.facebook.com/l.php?u=..., /redirect?url=..., /away?to=...
        decoded = urllib.parse.unquote(urllib.parse.unquote(absolute)).lower()
        if re.search(r"(https?://)(www\.)?" + re.escape(site) + r"([/?#:]|$)", decoded):
            redirected = True
    if direct:
        tokens = [set(r.split()) for r in direct]
        if any(not ({"nofollow", "ugc", "sponsored"} & t) for t in tokens):
            return "dofollow"
        if any("sponsored" in t for t in tokens):
            return "sponsored"
        if any("ugc" in t and "nofollow" not in t for t in tokens):
            return "ugc"
        return "nofollow"
    return "redirect" if redirected else "none"


def decode_body(raw: bytes, encoding: str | None, content_type: str) -> str:
    if encoding == "gzip":
        raw = gzip.decompress(raw)
    elif encoding == "deflate":
        raw = zlib.decompress(raw)
    m = re.search(r"charset=([\w-]+)", content_type or "", re.I)
    return raw.decode(m.group(1) if m else "utf-8", errors="replace")


# ---------------------------------------------------------------- checks

@dataclass
class Row:
    no: str
    platform: str
    url: str
    listed_status: str
    listed_rel: str
    result: str = ""
    http: str = ""
    brand: str = ""
    link_rel: str = "?"
    final_url: str = ""
    note: str = ""
    mismatch: list[str] = field(default_factory=list)


def evaluate(row: Row, status: int, final_url: str, body: str, brand_norm: str, site: str) -> None:
    row.http = str(status)
    row.final_url = final_url
    lower = body[:200_000].lower()
    parser = LinkParser()
    try:
        parser.feed(body)
    except Exception:  # malformed HTML: keep what was parsed
        pass
    text_norm = normalize(re.sub(r"<[^>]+>", " ", body))
    brand_found = bool(brand_norm) and brand_norm in text_norm
    row.brand = "yes" if brand_found else "no"
    row.link_rel = classify_links(final_url, parser.links, site) if site else "?"

    if status in (404, 410):
        row.result = "NOT_FOUND"
    elif status in (401, 403, 429, 503) or (any(m in lower for m in BOT_WALL_MARKERS) and not brand_found):
        row.result, row.note = "CHECK_IN_BROWSER", "blocked or bot check"
    elif status >= 400:
        row.result, row.note = "ERROR", f"HTTP {status}"
    elif not brand_found and any(m in normalize(parser.title + " " + lower[:5000]) for m in map(normalize, NOT_FOUND_MARKERS)):
        row.result, row.note = "NOT_FOUND", "soft 404 page"
    elif brand_found:
        row.result = "LIVE"
    else:
        row.result, row.note = "CHECK_IN_BROWSER", "brand not in HTML (JS-rendered page?)"
    if site and host_matches(host_of(final_url), site):
        row.note = (row.note + "; " if row.note else "") + "redirected to the main website"


def fetch(row: Row, brand_norm: str, site: str, ua: str, timeout: float) -> Row:
    req = urllib.request.Request(row.url, headers={
        "User-Agent": ua,
        "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en,vi;q=0.8",
        "Accept-Encoding": "gzip, deflate",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = decode_body(resp.read(MAX_BYTES), resp.headers.get("Content-Encoding"),
                               resp.headers.get("Content-Type", ""))
            evaluate(row, resp.status, resp.geturl(), body, brand_norm, site)
    except urllib.error.HTTPError as e:
        try:
            body = decode_body(e.read(MAX_BYTES), e.headers.get("Content-Encoding"), e.headers.get("Content-Type", ""))
        except Exception:
            body = ""
        evaluate(row, e.code, e.geturl() or row.url, body, brand_norm, site)
    except Exception as e:  # DNS, TLS, timeout, reset
        row.result, row.http, row.note = "ERROR", "-", f"{type(e).__name__}: {e}"[:120]
    return row


def render_recheck(rows: list[Row], brand_norm: str, site: str, timeout: float) -> None:
    """Re-check CHECK_IN_BROWSER rows in a real headless browser (optional)."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("note: --render needs `pip install playwright`; skipped", file=sys.stderr)
        return
    targets = [r for r in rows if r.result == "CHECK_IN_BROWSER"]
    if not targets:
        return
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for r in targets:
            try:
                resp = page.goto(r.url, timeout=timeout * 1000, wait_until="networkidle")
                evaluate(r, resp.status if resp else 0, page.url, page.content(), brand_norm, site)
                r.note = (r.note + "; " if r.note else "") + "rendered"
            except Exception as e:
                r.note = (r.note + "; " if r.note else "") + f"render failed: {type(e).__name__}"
        browser.close()


def compare(row: Row) -> None:
    listed = row.listed_status.lower()
    if listed in ("live", "✅") and row.result in ("NOT_FOUND", "ERROR"):
        row.mismatch.append(f"listed live, found {row.result}")
    if listed in ("pending", "parked") and row.result == "LIVE":
        row.mismatch.append(f"listed {listed}, now LIVE")
    if row.listed_rel and row.link_rel not in ("?", row.listed_rel.lower()) and row.result == "LIVE":
        row.mismatch.append(f"link_rel listed {row.listed_rel}, found {row.link_rel}")


# ---------------------------------------------------------------- I/O

def read_rows(path: str) -> list[Row]:
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        cols = {c.lower().strip(): c for c in reader.fieldnames or []}
        if "url" not in cols:
            sys.exit(f"{path}: no 'url' column (see templates/master-list.csv)")
        get = lambda rec, k: (rec.get(cols[k]) or "").strip() if k in cols else ""
        rows = []
        for i, rec in enumerate(reader, 1):
            url = get(rec, "url")
            if not url.lower().startswith(("http://", "https://")):
                continue
            rows.append(Row(get(rec, "no") or str(i), get(rec, "platform"), url,
                            get(rec, "status"), get(rec, "link_rel")))
        return rows


def to_markdown(rows: list[Row], brand: str, site: str) -> str:
    counts: dict[str, int] = {}
    for r in rows:
        counts[r.result] = counts.get(r.result, 0) + 1
    rels: dict[str, int] = {}
    for r in rows:
        if r.result == "LIVE":
            rels[r.link_rel] = rels.get(r.link_rel, 0) + 1
    out = [f"# Profile verification — {brand}", "",
           f"Checked {len(rows)} URLs logged-out; website: `{site or '-'}`.", "",
           "**Results:** " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())),
           "", "**Link to website (LIVE only):** " + (", ".join(f"{k} {v}" for k, v in sorted(rels.items())) or "-"),
           ""]
    mism = [r for r in rows if r.mismatch]
    if mism:
        out += ["## Disagrees with the master list", ""]
        out += [f"- #{r.no} {r.platform or r.url}: " + "; ".join(r.mismatch) for r in mism]
        out.append("")
    out += ["## Details", "", "| # | Platform | Result | HTTP | Brand | Link rel | Note | URL |",
            "|---|---|---|---|---|---|---|---|"]
    order = {"NOT_FOUND": 0, "ERROR": 1, "CHECK_IN_BROWSER": 2, "LIVE": 3}
    for r in sorted(rows, key=lambda r: (order.get(r.result, 9), _num(r.no))):
        note = r.note.replace("|", "/")
        out.append(f"| {r.no} | {r.platform} | {r.result} | {r.http} | {r.brand} | {r.link_rel} | {note} | {r.url} |")
    out += ["", "CHECK_IN_BROWSER rows are not failures: open them in a browser, logged out, and confirm by eye."]
    return "\n".join(out) + "\n"


def _num(s: str) -> float:
    try:
        return float(s)
    except ValueError:
        return float("inf")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", help="master list CSV")
    ap.add_argument("--brand", required=True, help="brand name as it should appear on profiles")
    ap.add_argument("--website", default="", help="main website domain, e.g. example.com")
    ap.add_argument("--out", help="write the Markdown report here (default: stdout)")
    ap.add_argument("--csv-out", dest="csv_out", help="also write a CSV report")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--timeout", type=float, default=20)
    ap.add_argument("--user-agent", default=DEFAULT_UA)
    ap.add_argument("--render", action="store_true", help="re-check CHECK_IN_BROWSER rows with headless Chromium")
    args = ap.parse_args()

    rows = read_rows(args.csv)
    if not rows:
        sys.exit("no rows with an http(s) URL")
    brand_norm = normalize(args.brand)
    site = host_of(args.website) if args.website else ""
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        list(pool.map(lambda r: fetch(r, brand_norm, site, args.user_agent, args.timeout), rows))
    if args.render:
        render_recheck(rows, brand_norm, site, args.timeout)
    for r in rows:
        compare(r)

    report = to_markdown(rows, args.brand, site)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"Wrote {args.out}")
    else:
        sys.stdout.write(report)
    if args.csv_out:
        with open(args.csv_out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["no", "platform", "url", "result", "http", "brand", "link_rel", "final_url", "note", "mismatch"])
            for r in rows:
                w.writerow([r.no, r.platform, r.url, r.result, r.http, r.brand, r.link_rel,
                            r.final_url, r.note, "; ".join(r.mismatch)])
        print(f"Wrote {args.csv_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
