# Changelog

All notable changes to this skill are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [1.1.0] - 2026-12-07

### Changed

- One ordering rule everywhere: the outcome decision is the most prominent thing on the page, and a small gating choice (on/off, channel) may come before it.
- New worked example, `texts-tab-mockup-20261207-2153.html`. It opens in a real problem state. The status sentence always describes the saved settings, and unsaved edits show on a separate "After you save: …" line. The primary fix is the option that already works ("Send the review text instead"), and making the album public asks first. The saved choice stays selectable when it is blocked, the cards are native radio buttons, and it no longer shows review gating. Earlier versions are in `docs/archive/`.
- The description now says "admin settings or configuration pages" and excludes an owner's own notification preferences, user management and audit logs.
- Each rule is stated once in `SKILL.md`, with detail in one reference file.
- The installer installs a pinned release tag, keeps backups in `~/.claude/skill-backups/` (outside the skills folder), restores the backup if the copy fails, and cannot run half-downloaded.
- Showcase site: readable before and after images, install commands that no longer hide under the Copy button, a logo that shows in dark mode, a table that stacks on phones, and a favicon.

### Added

- `page-types.md` rows for an owner's own notifications and for mixed pages, and a rule to build in the user's stack when they ask for working code.
- A rule against using choice cards to gate reviews.
- New test run: 18 trigger requests including 6 near-misses, behaviour tests with written assertions, and blind grading against a no-skill baseline. See `evals/RESULTS-20261207-2141.md`.
- `scripts/sync-mockup.sh` copies the newest example to the site's live demo.

## [1.0.0] - 2026-12-07

First public release.

### Added

- `SKILL.md` with the scope check, the six parts, page layout order and a hand-back checklist.
- Reference files: the six parts in depth, page types, edge cases E1 to E17, accessibility, and how to build a clickable mockup.
- Worked example: the boothroll.com Texts tab redesign as a clickable HTML mockup, with keyboard-accessible choice cards.
- Test prompts in `evals/`: two pages where the skill applies (notification settings, booking reminders) and two where it must not (a bookings table, a bug fix).
- Showcase site on GitHub Pages with the live mockup.
- One-line installer.

[1.1.0]: https://github.com/innerpi/goal-first-design/releases/tag/v1.1.0
[1.0.0]: https://github.com/innerpi/goal-first-design/commit/de5140b
