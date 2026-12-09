"""Offline tests for scripts/verify_profiles.py (local HTTP server, no internet).

Run: python3 -m unittest discover -s tests
"""
import csv
import sys
import http.server
import importlib.util
import tempfile
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("verify_profiles", ROOT / "scripts" / "verify_profiles.py")
vp = importlib.util.module_from_spec(spec)
sys.modules["verify_profiles"] = vp
spec.loader.exec_module(vp)

PAGES = {
    "/dofollow": (200, '<html><title>Kế Toán Example Co</title><a href="https://www.example.com/">site</a></html>'),
    "/nofollow": (200, '<p>Example Co.</p><a rel="noopener nofollow" href="https://example.com">site</a>'),
    "/ugc": (200, '<p>Example Co.</p><a rel="ugc" href="https://example.com">site</a>'),
    "/mixed": (200, '<p>Example Co</p><a rel="nofollow" href="https://example.com">a</a><a href="https://blog.example.com/x">b</a>'),
    "/redirect": (200, '<p>EXAMPLE CO</p><a href="https://l.facebook.com/l.php?u=https%3A%2F%2Fexample.com%2F">site</a>'),
    "/nolink": (200, '<p>Example Co</p><a href="https://other.org">x</a>'),
    "/accents": (200, '<p>Công ty Đông Á Example</p>'),
    "/missing": (404, "<h1>Not found</h1>"),
    "/soft404": (200, "<title>Page not found</title><p>Sorry</p>"),
    "/js": (200, '<div id="root"></div><script src="app.js"></script>'),
    "/blocked": (403, "<title>Just a moment...</title>"),
}


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        code, body = PAGES.get(self.path, (404, ""))
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *a):
        pass


class VerifyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.base = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def check(self, path, brand="Example Co", site="example.com"):
        row = vp.Row("1", "test", self.base + path, "", "")
        return vp.fetch(row, vp.normalize(brand), site, vp.DEFAULT_UA, 5)

    def test_rel_classification(self):
        cases = {"/dofollow": "dofollow", "/nofollow": "nofollow", "/ugc": "ugc", "/mixed": "dofollow",
                 "/redirect": "redirect", "/nolink": "none"}
        for path, rel in cases.items():
            r = self.check(path)
            self.assertEqual(r.result, "LIVE", path)
            self.assertEqual(r.link_rel, rel, path)

    def test_accent_insensitive_brand(self):
        self.assertEqual(self.check("/accents", brand="Cong ty Dong A").result, "LIVE")
        self.assertEqual(self.check("/dofollow", brand="ke toan example co").brand, "yes")

    def test_failures(self):
        self.assertEqual(self.check("/missing").result, "NOT_FOUND")
        self.assertEqual(self.check("/soft404").result, "NOT_FOUND")
        self.assertEqual(self.check("/js").result, "CHECK_IN_BROWSER")
        self.assertEqual(self.check("/blocked").result, "CHECK_IN_BROWSER")

    def test_network_error(self):
        row = vp.Row("1", "x", "http://127.0.0.1:1/", "", "")
        self.assertEqual(vp.fetch(row, "x", "", vp.DEFAULT_UA, 2).result, "ERROR")

    def test_compare_and_csv(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "m.csv"
            with open(p, "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["no", "platform", "url", "status", "link_rel"])
                w.writerow([1, "A", self.base + "/missing", "live", ""])
                w.writerow([2, "B", self.base + "/nofollow", "live", "dofollow"])
                w.writerow([3, "C", "", "parked", ""])
            rows = vp.read_rows(str(p))
            self.assertEqual(len(rows), 2)
            for r in rows:
                vp.fetch(r, vp.normalize("Example Co"), "example.com", vp.DEFAULT_UA, 5)
                vp.compare(r)
            self.assertIn("listed live, found NOT_FOUND", rows[0].mismatch)
            self.assertIn("link_rel listed dofollow, found nofollow", rows[1].mismatch)
            md = vp.to_markdown(rows, "Example Co", "example.com")
            self.assertIn("Disagrees with the master list", md)


if __name__ == "__main__":
    unittest.main()
