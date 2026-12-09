---
name: profile-backlink
description: Register one business across directories and profile sites (100+ profiles) to build an entity / backlink footprint — one locked identity, Google-first sign-in, time-boxed 2-site sessions, verified public URLs, a parked list for blocked sites, cross-linking and indexing. Use when asked to create, sync or audit business profiles / citations / profile backlinks for a business the user owns or is authorized to represent.
license: MIT
---

# Business Profile Registration

Register one business across directories and profile sites to build an entity / backlink footprint, at scale (target can be 100+ profiles). Field-proven end-to-end on a real 100-profile run for a Vietnamese services company (Nov 2026).

**Scope and responsible use.** Only register a business the user owns or is authorized to represent, with true data. Follow each platform's terms of service; never bypass CAPTCHAs, bot protection, phone/ID verification or geo-blocks; never create fake reviews, sock-puppet accounts or spam content. Platforms that refuse automated agents are owner-only.

Owner-facing guide: `HUONG-DAN-SU-DUNG.md` (in this folder) — how the owner runs this skill with an AI agent: what to prepare, sample commands, what the agent does, the owner-only batch, and the limits. Point the owner to it when they ask how to use the skill.

Reference files in this skill:
- `references/platform-pool.md` — the reusable candidate pool: every platform tried, grouped by outcome (works / verify-first / do-not-retry with the reason). Start every new business from this pool instead of researching from scratch.
- `references/example-master-list.md` — an anonymized master list modeled on the real 100-profile run (status legend, link rel column, directory pages, cross-link plan, owner-only batch), as the worked example of the output format.
- `references/untried-candidates.md` — 283 UNTRIED candidate platforms (domain + category only), not field-verified — work them as verify-first candidates and promote each into the pool's WORKS / DO-NOT-RETRY sections only after an actual attempt.

## Phase 0 — Lock the identity once

Collect before registering anywhere; never start with gaps:

- **First deliverable of every run: generate the brand info sheet.** Before registering anywhere, produce an XLSX brand info sheet by copying `templates/brand-info-sheet.xlsx` (or regenerating it with `python3 scripts/make_brand_sheet.py`), pre-filled with the locked identity below: columns `Mục | Thông tin | Số ký tự (live =LEN formula) | Tối đa | Gợi ý`, in four sections — (1) basic info (brand name, legal name, address, phone, contact email, website, country/city, founding year, industry, tax ID, hours); (2) bios in the four length tiers (micro 80 / short 150 / medium 300 / long 1,000) in VN + EN, plus 2–3 target keywords; (3) preferred username + fallbacks (≤15 chars), the registration email, avatar (square logo ≥400×400) and cover (~1500×500) specs; (4) the 2–3 strongest existing profiles for cross-linking. Name it `Mau-Thong-Tin-Ho-So-<Brand>.xlsx` and save it next to the master list. Every registration then copies verbatim from this sheet — it is the single source of truth for the whole run. The workbook has a second sheet, `Profile & Thông tin hồ sơ`, with exactly TWO columns: column A **Profile** — one row per profile (number, platform, public URL or the no-URL note, short status), kept in sync with the master list as profiles are added; column B **Thông tin hồ sơ** — the locked identity as one "field: value" line per row (including which bio tier to use where), so a registration session can read profiles and the exact info to paste side by side without opening anything else.

- Registered legal name, copied exactly from the business registration (never a shortened brand/NAP variant — directories that check documents will reject or split the entity).

- Founding year from the registration document (never a website milestone or brand story).

- Tax ID, HQ + branch addresses in the current administrative format, public email, hotline, opening hours, slogan, service list, customer count only if the business itself publishes it.

- Standard bios written once in VN + EN and reused verbatim everywhere — prepared in FOUR length tiers so any platform's cap is covered without editing on the spot: micro ≈80 chars (TikTok / slogan fields), short ≈150 chars (most bio fields; fits X 160 and Instagram 150), medium ≈300 chars (forum About fields), long ≈1,000 chars (company pages, YouTube, LinkedIn, directories — main services, service area, contact). Count characters when drafting each tier. (Field-observed caps: Peerlist caps at 120, HeyLink 50, CodePen 100, HackMD 160, Note 140, Luma ~144.)

- Logo file (square PNG) and brochure PDF if the business has one.

- Preferred username + two fallbacks; an account-holder convention for forms that demand a person (e.g. First "Example", Last "Co", title "Owner"); the owner's date of birth if platforms demand one (ask once, remember it, never substitute the founding date).

- One designated account (the company Gmail) for ALL registrations, with 2-step verification ON (ask the owner to confirm). Never write its password into files or memory; fetch verification codes and magic links from that mailbox in the browser yourself.

- Start the master list from `templates/master-list.csv` (one row per profile; columns `no, platform, url, status, link_rel, date_verified, notes`) and the handoff list from `templates/owner-handoff.md`. Keep a Markdown view of the master list if the owner prefers it (see `references/example-master-list.md`), but the CSV is what `scripts/verify_profiles.py` reads.

## Phase 1 — Harvest what already exists (free wins first)

Before creating anything, check for pre-existing presence and count what verifies:

- Official social channels (Facebook, Instagram, TikTok, X, YouTube, Threads, LinkedIn profiles).

- Auto-generated data records (tax/business registries, Opencorporates, D&B, Cybo and local equivalents) — verify the data; flag wrong legal-rep / tax-ID contamination to the owner, but do not contact third parties about it unprompted.

- Map listings (Google Business Profile, Bing Places, Apple Maps, HERE, Waze, TomTom) and older accounts from previous attempts.

- Update editable stale profiles to the locked standard; never force a duplicate.

## Phase 2 — Registration waves

- Run parallel browser sessions with **at most 2 sites per session**. Field lesson: 3–4-site sessions repeatedly died mid-run; 2-site sessions finished reliably. Use single-site sessions for stubborn platforms.

- Order: high-value directories first (Google Business, Crunchbase, Clutch-type), then publishing/profile sites, then link pages, then the creator/dev/audio long tail from the pool.

- Pace the waves across days: spread registrations out (a modest batch per day) instead of creating hundreds of profiles in one burst — it looks natural to platforms, lowers bulk-registration lock risk, and avoids draining rate limits in a single day.

- Time-box about 5 minutes per step. Credential waits (a secure-entry card) cap at **4 minutes**, then skip that site and move on.

- Save every verified URL in ONE master list the moment it verifies; keep a per-wave tracker for in-flight candidates. Report progress leading with the running TOTAL count, and batch-report parked/skipped sites at the end instead of interrupting the owner per site.

## Sign-in decision tree (apply per site, with one exception)

The one exception is the owner-agreed batch sitting described in **Passwords: one unique password per site** below.

1. Google SSO offered → sign in with the company Google account; fetch any code/link from the company mailbox yourself.
2. Google SSO works but the site then demands its own password (Viblo, Strikingly pattern) → PARK into the password batch. Never invent, type or store a password yourself, and never run a secure-entry-card campaign at the owner outside the agreed batch sitting.
3. Email + password only, no Google → PARK the same way, with the same sole exception.
4. Mandatory phone/SMS verification with no skip (Beehiiv pattern), ID upload, or employer phone-OTP / business-license upload → PARK as owner-only. Never use a personal number unprompted. If the owner has ordered stuck groups cancelled, drop them entirely and replace them with fresh candidates from the pool.
5. Bot walls (CAPTCHA, press-and-hold, Turnstile, DataDome) and country blocks → do not try to defeat them. If the owner is present they may complete a human check themselves; otherwise PARK and list the site in the owner-only batch. Sites that explicitly refuse AI agents (e.g. Reddit) are owner-only.
6. A sign-in fails once → exit that platform and do the next one. No retry loops inside a session.

## Passwords: one unique password per site

Security rule: **every site gets its own strong, unique password**, generated and stored in the owner's password manager (Bitwarden, 1Password, KeePassXC, the browser's built-in manager…). Reusing one company password across 100+ sites means a single leaked site exposes all the others (credential stuffing). If the owner asks to reuse one password anyway, warn once in one sentence, then follow the owner's decision and note it in the handoff list.

- The agent never sees, generates, types or stores a password value. Never ask for one in chat, never write one into files or memory, and never claim to have entered one.
- A credential vault / secure-entry card generally cannot copy a saved password onto a brand-new signup form. The owner types (or pastes from the password manager) the password once into that site's card; only then is it saved for that site.
- Never tell the owner a password was applied to a waiting session until that session actually moves past its card; report only what the session shows.
- Batch sitting: do not open password-card sites one by one across separate sessions. Collect the waiting sites into one list and, only when the owner has agreed, reopen them together in one sitting so the owner fills each card once (~10 minutes). This sitting is the sole exception to steps 2 and 3 of the sign-in decision tree.
- Protect the root account: the company Google account behind every SSO sign-in must have 2-step verification on and up-to-date recovery options. Put a check of this in the Phase 0 checklist and the owner handoff list.

## Verify everything — sessions die silently

- A profile counts ONLY when its public URL opens (logged-out view) and shows the locked name, bio and logo. Verify it yourself before adding it to the master list.

- While verifying, record whether the profile's website link is dofollow or nofollow: inspect the link on the public page (browser Inspect → the anchor's `rel` attribute; no `rel="nofollow"` means dofollow). Note it in the master list next to the URL.

- Browser sessions often die without a report AFTER finishing the work (recovered this way in the field: Spreaker, 500px, Webflow, HackMD, Wattpad). When a session dies: (a) list the browser windows — surviving tabs reveal the profile URLs; (b) fetch the suspected public URLs directly and check their content; (c) relaunch only what is actually missing, framed as a "verify and finish" task.

- Distinguish states in the tracker: live / submitted-pending-review / pre-existing-unclaimed / created-but-unpublished. Never report a pending-review URL as live.

- Bulk check: run `python3 scripts/verify_profiles.py master-list.csv --brand "<brand name>" --website <main-domain>` after each wave and before the final report. It fetches every URL logged-out and reports HTTP status, whether the brand name appears, and whether the link to the main website is dofollow or nofollow. Pages rendered by JavaScript or behind bot walls come back as `CHECK_IN_BROWSER` — open those in the browser yourself. The script never changes the master list; update `status`, `link_rel` and `date_verified` from its report.

## Fill rules

- Never invent data: no made-up rates, prices, founding years or client counts. Use only locked values; leave optional fields blank.

- Adapt to platform limits without asking: bio character caps (HackMD 160, Luma ~144, CodePen 100 — shorten while keeping name, services, hotline), bios that ban contact info (Dribbble), free plans with no website field (put the URL in the bio text), platform-assigned usernames that cannot change (LeetCode), taken usernames (use the fallbacks). Note each quirk in the tracker.

- Free plans only: never enter payment details; never connect payout methods (Ko-fi, Buy Me a Coffee, Gumroad, Streamlabs tips stay unconnected); decline auto-renewing trials and pick the true free tier (e.g. Ucraft's Website plan, not the Shop trial); never pay a claim fee (e.g. Foursquare $20) without the owner's explicit say-so.

- Content restraint: profile shells only — no posts, articles, events, job listings or gigs unless the owner asked. A first intro article needs the owner's approval before it is published anywhere. Publishing the owner's own brochure as flipbooks (Scribd, Calameo, Flipsnack, FlipHTML5) is the standing exception.

## Phase 3 — Cross-linking

- Pick one link hub (About.me) that lists ALL profiles. Every profile links to the main website; profiles with room also link siblings; one-link platforms point to the hub.

- Add cross-links during creation whenever the field exists, to avoid a second pass.

## Phase 4 — Help search engines discover the profiles (indexing)

Reality first:
- Profiles live on third-party domains, so they cannot be submitted to Google Search Console or Bing Webmaster Tools (those accept only properties you own). There is no way to "force" Google to index another site's page.
- Google retired its sitemap ping endpoint in 2023 and has never used Ping-O-Matic. Pinging only notifies a few blog/RSS aggregators; treat it as optional and never describe it as notifying Google.
- Most profile links are `nofollow`. The real value of the footprint is a **consistent business entity** (same name, address, phone and website everywhere) plus referral and brand-search visibility, not PageRank. Never promise rankings or instant indexing.

Steps, strongest first:

1. **Link the profiles from the owner's own website.** This is the most reliable discovery path because the owner controls the site and can submit it:
   - add a "Find us on" block (footer or About/Contact page) linking the main profiles;
   - add `Organization` (or `LocalBusiness`) JSON-LD with a `sameAs` array of the official profile URLs — use `templates/organization-schema.jsonld`. This also ties the profiles to the entity for Google's Knowledge Graph;
   - then request indexing of that page in Google Search Console (URL Inspection → Request indexing) and submit it via **IndexNow** (Bing, Yandex, Naver, Seznam; not Google) or Bing Webmaster Tools. These steps are owner-only if the agent has no access to the site; put them in the handoff list.
2. **One or two directory pages on crawl-friendly properties.** The About.me hub (Phase 3) plus at most one or two pages such as a WordPress.com or Blogger static page titled "Official profiles of <Business>", listing the profiles as clickable links with plain platform-name anchors (no keyword-stuffed anchors), with an intro line giving legal name, website and hotline. Do not spread the same 100-link list across many properties — mass link pages look like a link scheme and add nothing.
3. **Optional ping.** After publishing a WordPress/Blogger directory page, it may be submitted to Ping-O-Matic (blog name, home URL, RSS feed: WordPress `/feed/`, Blogger `/feeds/posts/default`). Low value; skip if time is short.
4. **Verify and set expectations.** Open each directory page logged-out, spot-check several hrefs (especially long/easily-mangled URLs), and record the directory page URLs in the master list. Run `scripts/verify_profiles.py` on the master list. Indexing takes days to weeks; spot-check later with `site:<platform-domain> "<brand>"` searches and report how many profiles are indexed, without promising more.

Worked example (100-profile run, Nov 2026): About.me hub with all profiles, a WordPress.com page with 94 links and a Blogger page with 70 links (both pinged), plus a links section on the Google Sites page. In hindsight the `sameAs` markup on the main website should have come first.

## Owner-only batch (collect silently, hand over once)

Claim and verification steps only the owner can finish — Google Business ownership transfer, Bing PIN verification, Trustpilot activation through the domain email, Apple ID claim, LinkedIn Company Page (needs a personal admin), Zalo OA, employer license uploads — go into ONE batch list (start from `templates/owner-handoff.md`) handed to the owner at the end, not one interruption per site.

## Requirements

- The skill needs a browser-automation tool (any agent browser or browser MCP server) and read access to the company mailbox for verification codes. A spreadsheet tool is useful for the brand info sheet.

- If the host agent offers connector or skill search, use it to find these; otherwise look for a maintained browser / email MCP server.
