# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [1.1.0] — 2026-12-09

### Added
- `scripts/verify_profiles.py`: bulk logged-out check of the master list. Reports live / not found / check in browser, whether the brand appears, dofollow / nofollow / ugc / redirect link to the main website, and mismatches with the master list. Uses only the standard library, with optional `--render` via Playwright.
- `scripts/make_brand_sheet.py`: builds the brand info sheet XLSX with `=LEN` character counts and an over-length highlight.
- `templates/`: `brand-info-sheet.xlsx`, `brand-identity.example.json`, `master-list.csv`, `owner-handoff.md`, `organization-schema.jsonld`.
- `tests/test_verify_profiles.py`: offline tests using a local HTTP server.

### Changed
- **Passwords:** the skill now requires a unique password per site from the owner's password manager, plus 2-step verification on the company Google account. Reusing one password across sites is no longer the standing rule.
- **Phase 4 rewritten** as "help search engines discover the profiles":
  - linking from the owner's own website with `sameAs` markup now comes first, followed by Search Console and IndexNow submission of that page;
  - at most one or two directory pages;
  - Ping-O-Matic is optional, and the text states that Google does not use it;
  - the text is explicit that most profile links are nofollow and that third-party pages cannot be force-indexed.

## [1.0.0] — 2026-12-09

First open-source release under the MIT License.

### Added
- `LICENSE` (MIT), `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `.gitignore`.
- YAML frontmatter in `SKILL.md` (`name`, `description`, `license`) so it loads as a standard Agent Skill.
- A "Scope and responsible use" rule in `SKILL.md`.
- Release metadata in `skill.yaml` (version, license, author, tags).

### Changed
- The real client master list was replaced by `references/example-master-list.md`, fully anonymized (no real business name, tax IDs, people, emails or URLs).
- The imported candidate list became `references/untried-candidates.md`, reduced to platform domain + category; third-party scores and notes removed.
- `SKILL.md`, `HUONG-DAN-SU-DUNG.md` and `references/platform-pool.md` made agent-neutral (no product- or client-specific names or local paths).
- Bot-wall rule: the skill no longer tries to get past CAPTCHA / bot checks; such sites are parked or left to the owner.

### Removed
- Internal self-improvement metadata (message IDs, run IDs) from `skill.yaml`.
