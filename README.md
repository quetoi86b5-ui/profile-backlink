# profile-backlink

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An **Agent Skill** for registering one business across directories, profile sites and social platforms at scale (100+ profiles), to build a consistent entity / citation / profile-backlink footprint.

It is a method, not a bot. It tells an AI agent that has a browser how to run the job safely and repeatably:

- **One locked identity.** Legal name, founding year, address, hotline and bios in four length tiers are fixed once in a brand info sheet and copied verbatim everywhere.
- **Google-first sign-in.** Sites without SSO, or with SMS or ID checks, are parked and handed to the owner in one batch at the end.
- **Time-boxed waves.** At most 2 sites per browser session, about 5 minutes per step, spread over several days.
- **Verify before counting.** A profile counts only when its public URL opens logged-out. The master list records whether the website link is dofollow or nofollow.
- **Cross-linking and discovery.** One hub (About.me), `sameAs` markup and a "Find us on" block on the main website, and one or two directory pages. The skill states plainly that third-party pages cannot be force-indexed.
- **Unique passwords.** Every site gets its own password from the owner's password manager. The agent never sees a password.

The method was field-tested on a real run of 100+ profiles in November 2026.

> Tiếng Việt: xem [HUONG-DAN-SU-DUNG.md](HUONG-DAN-SU-DUNG.md) — hướng dẫn cho chủ doanh nghiệp.

## Repository layout

| Path | What it is |
|---|---|
| [`SKILL.md`](SKILL.md) | The skill itself: phases 0–4, sign-in decision tree, fill rules, verification, cross-linking, indexing |
| [`skill.yaml`](skill.yaml) | Metadata (name, version, license, tags) |
| [`HUONG-DAN-SU-DUNG.md`](HUONG-DAN-SU-DUNG.md) | Owner guide (Vietnamese): what to prepare, how to ask the agent, what only the owner can do |
| [`references/platform-pool.md`](references/platform-pool.md) | Platforms already tried, grouped as **works / verify-first / do-not-retry**, with the reason for each |
| [`references/untried-candidates.md`](references/untried-candidates.md) | 283 more candidate platforms that nobody has tried yet (domain + category) |
| [`references/example-master-list.md`](references/example-master-list.md) | Anonymized example of the output: master list, status legend, directory pages, cross-link plan |
| [`templates/`](templates/) | Brand info sheet (XLSX), example identity JSON, master list CSV, owner handoff list, `Organization` JSON-LD with `sameAs` |
| [`scripts/verify_profiles.py`](scripts/verify_profiles.py) | Checks every URL in the master list logged-out: live / 404 / needs browser, brand present, dofollow or nofollow |
| [`scripts/make_brand_sheet.py`](scripts/make_brand_sheet.py) | Builds the brand info sheet, blank or pre-filled from a JSON identity |
| [`tests/`](tests/) | Offline tests for the verifier |

## Install

The skill is a folder with a `SKILL.md` that starts with YAML frontmatter, so any agent that loads Agent Skills can use it.

**Claude Code**: copy or clone it into your skills directory:

```bash
# personal (all projects)
git clone https://github.com/quetoi86b5-ui/profile-backlink ~/.claude/skills/profile-backlink

# or per project
git clone https://github.com/quetoi86b5-ui/profile-backlink .claude/skills/profile-backlink
```

**Other agents**: load `SKILL.md` as instructions and give the agent read access to the `references/` folder.

### What the agent needs

- A browser-automation tool (an agent browser or a browser MCP server).
- Access to the company mailbox, to read verification codes and magic links.
- Optional: a spreadsheet tool for the brand info sheet (XLSX).

## Usage

Example prompts:

- "Use the profile-backlink skill to register profiles for <company>."
- "Continue registering the untried platforms in the pool for <brand>."
- "Check which of <brand>'s profiles are still live."

### Scripts

```bash
# brand info sheet, pre-filled from a JSON identity (needs: pip install openpyxl)
python3 scripts/make_brand_sheet.py -i my-identity.json -o Mau-Thong-Tin-Ho-So-MyBrand.xlsx

# verify every profile in the master list (standard library only)
python3 scripts/verify_profiles.py master-list.csv --brand "My Brand" --website mybrand.com \
    --out report.md --csv-out report.csv
# optional: re-check JS-rendered / blocked pages in headless Chromium (pip install playwright)
python3 scripts/verify_profiles.py master-list.csv --brand "My Brand" --website mybrand.com --render

# run the tests
python3 -m unittest discover -s tests
```

`verify_profiles.py` only reads. It never edits the master list. Rows it cannot confirm come back as `CHECK_IN_BROWSER` (bot wall, or a page rendered by JavaScript), and those should be checked by eye.

The agent first asks for any missing identity data and produces the brand info sheet. It then works through the platform pool in waves, keeps one master list, and ends with an owner-only batch of steps it cannot do itself, such as ownership claims, PIN or SMS verification and password entry.

## Responsible use

Read this before you run the skill.

- Only register a business **you own or are authorized to represent**, and use **true data**.
- Follow each platform's **terms of service**. Some platforms forbid automated sign-up or AI agents. Those are owner-only.
- The skill does **not** bypass CAPTCHAs, bot protection, phone/ID verification or geo-blocks. Keep it that way.
- No fake reviews, sock-puppet accounts, spam posts or paid plans. Profiles are shells. The owner approves any content before it is published.
- Indexing takes days to weeks. Nothing here guarantees rankings.

The authors are not responsible for accounts suspended or content removed by third-party platforms. See the MIT [LICENSE](LICENSE) for the full disclaimer.

## Contributing

Field reports are the most useful contribution: a platform that now works, broke, changed its link policy or shut down. See [CONTRIBUTING.md](CONTRIBUTING.md). **Never commit real customer data.**

## License

[MIT](LICENSE) © 2026 quetoi86b5-ui
