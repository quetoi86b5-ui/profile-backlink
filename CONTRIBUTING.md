# Contributing

Thanks for helping improve `profile-backlink`. Most contributions are field reports: you ran the skill, and a platform behaved differently from what `references/platform-pool.md` says.

## Reporting a platform result

Open an issue or pull request with:

- **Platform** and its URL.
- **Outcome**: works / verify-first / do-not-retry (dead, blocked, parked, owner-only).
- **Why**: the concrete blocker or field note (e.g. "Google SSO, then forces its own password", "website field is nofollow", "bio capped at 160 chars").
- **Date tried** (platforms change often).

When a platform from `references/untried-candidates.md` has been tried, move it out of that file into section A, B or C of `platform-pool.md`.

## Rules for pull requests

- **No real customer data.** Never commit real business names, tax IDs, addresses, phone numbers, emails, people's names, profile URLs of a real client, or passwords. Use the `Example Co.` placeholders from `references/example-master-list.md`.
- **No third-party content you can't license.** Only add facts you observed yourself, or link to the source instead of copying it. Everything in this repo is released under MIT.
- **Keep the skill safe.** Changes must not teach the agent to bypass CAPTCHAs, bot protection, phone/ID verification or geo-blocks, to pay for anything, to create fake reviews or accounts, or to post content without owner approval.
- Keep `SKILL.md` concise: rules the agent must follow go there; long lists go in `references/`.
- Add a line to `CHANGELOG.md` under an `Unreleased` heading.

## Language

`SKILL.md` and the references are in English so any agent can use them; `HUONG-DAN-SU-DUNG.md` is the Vietnamese owner guide. Translations of the owner guide into other languages are welcome as `HUONG-DAN-SU-DUNG.<lang>.md` or `GUIDE.<lang>.md`.
