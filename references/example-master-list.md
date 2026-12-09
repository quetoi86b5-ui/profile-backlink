# Example master list — "Example Co."

> **Anonymized example.** This file shows the *format* of the master list the skill keeps during a run. It is modeled on a real 100-profile run (Nov 2026), but the business name, usernames, URLs, tax IDs, addresses and people have all been replaced with placeholders. The platform names, status types and field notes reflect what actually happened on each platform.

Placeholders used below:
- Brand: **Example Co.** — legal name *Example Services Company Limited*
- Main website: `https://example.com`
- Preferred username chain: `exampleco` → `examplecovn` → `exampleco-official`
- Tax ID: `0000000000`

One master list per business. Add a row the moment a profile verifies (public URL opens logged-out and shows the locked name, bio and logo). Lead every progress report with the running TOTAL.

## Status legend

| Icon | Meaning |
|---|---|
| ✅ | Live — public URL verified logged-out |
| ⏳ | Submitted / pending platform review — do **not** count as live |
| ⚠️ | Pre-existing record, unclaimed or with wrong data — owner action or correction needed |
| ⏸ | Parked — blocked (password, SMS, bot wall, maintenance); retry later or owner-only |

## Main channels

- Website: https://example.com
- Facebook: https://www.facebook.com/exampleco

## Profiles

| # | Platform | Profile URL | Link rel | Status |
|---|----------|-------------|----------|--------|
| 1 | Medium | https://medium.com/@exampleco | nofollow | ✅ Created (logo avatar) |
| 2 | SlideShare (pre-existing) | https://www.slideshare.net/exampleco | — | ⚠️ Already existed — claim/sync later |
| 3 | WordPress.com | https://examplecovn.wordpress.com/ + https://profiles.wordpress.com/examplecovn/ | dofollow | ✅ Account pre-existed; template About/footer ("123 Example Street") replaced with real data + 7 cross-links |
| 4 | Gravatar | https://gravatar.com/examplecovn | nofollow | ✅ Logo avatar, verified public |
| 5 | Substack | Handle @exampleco (no public URL yet) | — | ⏸ Account suspended at the claim-URL step as suspected spam; appeal under review |
| 6 | About.me (hub) | https://about.me/exampleco | nofollow | ✅ Cross-link hub — lists ALL profiles |
| 7 | Tumblr (pre-existing) | https://exampleco.tumblr.com | dofollow | ✅ Description updated to the standard bio |
| 8 | Quora | https://www.quora.com/profile/Example-Co | nofollow | ✅ Bio + website + logo |
| 9 | Issuu | — | — | ⏸ Account exists under the company mail with a different password — owner-only |
| 10 | Scribd | https://www.scribd.com/user/000000000/Example-Co | nofollow | ✅ Brochure published; avatar upload silently failed |
| 11 | Vimeo | https://vimeo.com/exampleco | nofollow | ✅ Bio + website + logo |
| 12 | Dailymotion | https://www.dailymotion.com/user/exampleco | — | ✅ No website field — URL put in bio (not rendered publicly) |
| 13 | Blogger (pre-existing) | https://exampleco.blogspot.com/ | dofollow | ✅ Already existed — not recreated |
| 14 | Google Sites | https://sites.google.com/view/example-co | dofollow | ✅ Published one-pager + button to main site |
| 15 | Clutch | https://clutch.co/profile/example-co | — | ⏳ Free profile created, waiting for Clutch review |
| 16 | Trustpilot | https://www.trustpilot.com/review/example.com | — | ⏳ Page pre-existed unclaimed; activation goes to the domain mailbox (owner-only) |
| 17 | Wellfound | https://wellfound.com/company/example-co | nofollow | ✅ Company page, logo + EN description + website |
| 18 | Dun & Bradstreet | https://www.dnb.com/business-directory/company-profiles/example-co.000 | — | ⚠️ Scraped record with WRONG tax ID + founding year — corrections go through the local partner |
| 19 | Apple Maps | https://maps.apple.com/place?place-id=EXAMPLE | — | ⚠️ Place exists, wrong category — claim needs the owner's Apple ID |
| 20 | Google Business Profile | Place ID: EXAMPLE | — | ⏳ Listing managed by an old personal account — ownership request sent to the company account |
| 21 | Foursquare | https://business.foursquare.com/places/EXAMPLE | — | ✅ Listing created with correct data; NOT claimed (claim fee — never pay) |
| 22 | Crunchbase | https://www.crunchbase.com/organization/example-co | nofollow | ✅ Legal name, website, founding year, logo |
| 23 | Local business-data site | https://data-site.example/0000000000-example-co | — | ⚠️ Auto-generated record: legal representative contaminated from another tax ID — flag to owner, do not contact third parties |
| 24 | Hashnode | https://hashnode.com/@exampleco | nofollow | ✅ About with website + hotline |
| 25 | Wix | https://exampleco.wixsite.com/example-co | dofollow | ✅ Free one-page site published |
| 26 | TomTom | Map Share report ID: EXAMPLE | — | ⏳ New place submitted, waiting for review |
| 27 | Notion | https://example.notion.site/Example-Co-0000 | — | ✅ Public intro page |
| 28 | Twitch | https://www.twitch.tv/examplecoofficial | nofollow | ✅ Preferred username taken by a stranger — used fallback |
| 29 | LeetCode | https://leetcode.com/u/AbCdEf123/ | nofollow | ✅ Username assigned by the platform, cannot change |
| 30 | Ucraft | https://exampleco.ucraft.site/ | — | ✅ Free plan blocks outbound links — website shown as plain text |
| … | … | … | … | (continue until the target count) |
| 100 | Firstory | https://exampleco.firstory.cc/ | nofollow | ✅ Podcast show shell, 0 episodes — **100th profile, target reached** |

## Directory pages (Phase 4 — force indexing)

| Page | URL | Links | Pinged |
|---|---|---|---|
| WordPress.com static page | https://examplecovn.wordpress.com/official-profiles/ | 94 | ✅ Ping-O-Matic |
| Blogger static page | https://exampleco.blogspot.com/p/official-profiles.html | 70 | ✅ Ping-O-Matic |
| Notion section | (on the Notion page above) | 68 | — |
| Google Sites section | (on the Google Sites page above) | 7 key links + hub | — |

## Cross-linking plan

Rule: every profile links to the main website; profiles with room also link siblings; one-link platforms point to the hub.

| Profile | Where the link goes | Points to |
|---------|---------------------|-----------|
| About.me | Links section (central hub) | Website + ALL other profiles |
| Medium | About page | Website, WordPress, About.me, Facebook |
| WordPress.com | About page + Links widget | Website, Medium, About.me, Facebook |
| Gravatar | Websites + About | Website + main profiles |
| Tumblr | Blog description + Contact page | Website + About.me |
| Quora | Bio + credentials | Website, Medium |
| Scribd / Issuu | Bio + inside the uploaded brochure | Website, About.me |
| Vimeo / Dailymotion / Flickr | Channel About | Website, About.me |
| Blogger / Google Sites | About page + blogroll | Website + all main profiles |

## Owner-only batch (hand over once, at the end)

- Google Business Profile ownership transfer
- Trustpilot activation via the domain mailbox
- Apple Maps claim (owner's Apple ID)
- Issuu password recovery
- Employer-verification uploads on job sites (business licence + phone OTP)
