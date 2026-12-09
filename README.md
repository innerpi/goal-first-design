# Goal-first design

**A Claude Code skill for designing admin and settings pages that start with what the user wants to happen.**

By Dan Goneau · MIT License · [Showcase and live demo](https://innerpi.github.io/goal-first-design/)

![The redesigned Texts tab: a row of three buttons for how the text goes out, then three outcome cards, one selected and one greyed out with a Make album public link](docs/images/hero-20261207-2209.png)

## What it does

Most settings pages are a long list of checkboxes and dropdowns. Each one makes sense on its own, but the owner has to combine them in their head to work out what their customer will actually get.

This skill teaches Claude a different way to build those pages. The page starts with the one choice that changes what someone else gets (a guest, a staff member or a customer). It shows that person's path, previews what they will see, checks whether everything is ready, and tucks rare settings into a closed Advanced section.

Dan calls this **guided goal-first** design. The skill also tells Claude when **not** to use it: for bug fixes, data tables, dashboards and other pages where it would only get in the way.

## Why it matters

- **Owners stop guessing.** They see the result before they save, not after a customer complains.
- **Fewer settings to understand.** Anything the app can check by itself (Is the album public? Is the link set?) stops being a setting and becomes a ✓ or a !.
- **Problems come with a fix.** "Nothing has gone out yet: this album is private" sits at the top with a button, instead of a log line buried mid-page.
- **The structure carries across products.** Fonts and colours stay your own. Only the order and the parts carry over.

## Before and after

The case study is the Texts tab in [boothroll.com](https://boothroll.com), which texts photo booth guests after an event.

**Before:** 15 equal-weight checkboxes and dropdowns, split across two tabs. The most important choice ("Review only for this album") was a small checkbox in the middle. Status read like a system log.

| "Automatic" tab | "This event" tab |
|---|---|
| <img src="docs/images/before-automatic-tab-blurred-20261207-1115.png" alt="The old Automatic tab: a long list of checkboxes and dropdowns, each marked Business default" width="420"> | <img src="docs/images/before-this-event-tab-20261207-1115.png" alt="The old This event tab: only the event name and a Create event button" width="420"> |

**After:** one page. A status sentence and timeline at the top, with a fix button when something is blocking the send. Then four numbered sections: a compact choice of how the text goes out, what it does (three big outcome cards, each showing the guest's path), what guests will see (a live preview with checks beside it), and when. Rare settings sit in a closed Advanced section.

| Desktop | Phone (375px) |
|---|---|
| <a href="docs/images/after-desktop-20261207-2209.png"><img src="docs/images/after-first-screen-20261207-2209.png" alt="First screen of the redesigned Texts tab at desktop width: the on-hold status, the timeline, the how-it-goes-out choice and the three outcome cards" width="520"></a> | <a href="docs/images/after-phone-20261207-2209.png"><img src="docs/images/after-phone-first-screen-20261207-2209.png" alt="First screen of the redesigned Texts tab at phone width" width="220"></a> |

Click either image for the full page.

[Open the live mockup](https://innerpi.github.io/goal-first-design/mockup.html): it opens on hold because the album is private, offers **Switch to the review text** as the main fix and **Make album public…** (which asks first), and greys out one option. Any unsaved change shows an "After you save" line under the status.

## The six parts

Use only the parts a page needs.

| | Part | Use it when | Skip it when |
|---|---|---|---|
| <img src="docs/images/parts/p1-numbered-sections.svg" width="160" alt="Three numbered sections stacked down the page"> | **1. Numbered sections** | The order matters: how, then what, then preview, then when | Sections are independent |
| <img src="docs/images/parts/p2-choice-cards.svg" width="160" alt="Three choice cards, one selected, one greyed out with a fix link"> | **2. Choice cards** | The main decision has 2 to 4 options with different outcomes. Each card shows what the end user goes through. | 5+ options, wording-only differences or a plain on/off |
| <img src="docs/images/parts/p3-live-preview.svg" width="160" alt="Two phone screens: the text message, then the page it opens"> | **3. Live preview** | Someone receives or sees something that changes with the settings. Use real values. | Nothing visible results |
| <img src="docs/images/parts/p4-checks.svg" width="160" alt="A list of checks, one warning first with a Fix link, three passing"> | **4. Readiness checks (✓ / !)** | The outcome depends on facts the app already knows. Problems first, each with a fix link. | No such facts |
| <img src="docs/images/parts/p5-status-timeline.svg" width="160" alt="A green status sentence above a timeline of skipped, next and pending sends"> | **5. Status sentence and timeline** | The thing runs over time on its own. One plain sentence at the top, with a fix button. | It takes effect instantly |
| <img src="docs/images/parts/p6-timing-advanced.svg" width="160" alt="A timing sentence with a Change button, and a closed Advanced row"> | **6. Timing sentence and Advanced** | There is a schedule, or there are rarely changed settings | No time element, or only one or two rare settings |

Two rules hold across all six. Grey out an option the owner can fix, with the reason and a fix link, and hide one that can never apply. And never put anything in Advanced that can silently stop the outcome.

Full detail: [`references/six-parts.md`](skills/goal-first-design/references/six-parts.md).

## When to use it, and when not

The test: **does a choice on this page change what someone else experiences?**

| Use it | Do not use it |
|---|---|
| Notification and reminder settings | Bug fixes and small changes to an existing page (keep the layout, suggest the pattern instead) |
| Automated texts, emails and follow-ups | Data tables and lists (bookings, orders, staff) |
| Sharing and privacy settings | Dashboards |
| First-time setup and onboarding | Marketing and landing pages |
| Kiosk operator settings behind the PIN | Store product pages (the theme's variant picker is right) |
| Integration settings (only the checks and a sync status sentence) | Guest-facing kiosk screens |

Full table, including record editors, confirm dialogs, destructive actions and read-only views: [`references/page-types.md`](skills/goal-first-design/references/page-types.md).

## Edge cases it handles

The skill covers 17 edge cases. The ones that come up most:

- **Two big decisions on one page.** Two numbered sections, in the order people think of them. Big cards for at most one.
- **Business defaults vs one item.** Same layout at both levels. Mark only what differs ("Changed for this album · Reset"), not every row.
- **Power users.** No Next buttons, no "Are you sure?" on routine changes, Save always reachable.
- **Read-only roles.** They see the outcome, not greyed-out controls.
- **Bulk edits.** Preview one real sample and state the count: "Applies to 20 albums. 3 have problems."
- **Empty, loading and error states.** Defaults pre-chosen, layout kept while loading, errors as one sentence with a fix button.

All 17: [`references/edge-cases.md`](skills/goal-first-design/references/edge-cases.md).

## Trade-offs

This pattern is not free. Be honest with yourself about the cost.

| Gains | Costs |
|---|---|
| Owners see the result before they save | **Previews take build time.** A real preview can cost more than the page. The skill allows a template filled with real values and asks before building a rendering engine. |
| "Only if..." settings disappear into automatic checks | **The app must know the facts.** Each check needs a real data source. |
| The main decision is impossible to miss | **More vertical space.** Cards and previews take room that a dense form does not. |
| Problems arrive with a fix button | **Slower for power users if built carelessly.** The skill keeps every section visible, Save always reachable and the keyboard working end to end, so repeat edits stay fast. |
| One consistent structure across products | **Not everything fits.** Used by habit on simple pages, it adds clutter. The skill says when to skip it. |

## How to ask for it

The skill loads on its own when you ask Claude to build or redesign a settings, admin or setup page. You can also name it:

- "Make this goal-first."
- "Redesign the reminder settings like the Texts tab."
- "Use a guided layout for the sharing settings. Show me a clickable mockup first."
- "Build the notification settings page for the salon app."
- "This settings page is a wall of checkboxes. Declutter it."

It will **not** take over when you ask for a bug fix on a settings page. It finishes the fix and, at most, suggests the pattern in one sentence.

## The principles behind it

The pattern applies well-established ideas from interaction design to admin pages.

- **Goals before tasks.** Alan Cooper's goal-directed design separates what a person wants to achieve from the steps the software makes them take. Choice cards name the goal ("Google review") and show the steps the end user takes. Source: Cooper, Reimann, Cronin and Noessel, *About Face: The Essentials of Interaction Design*, 4th ed., Wiley, 2014.
- **Show outcomes, not just options.** Don Norman's gulf of evaluation is the gap between what a system did and what the person can tell it did. The live preview and the status sentence close that gap. Source: Norman, *The Design of Everyday Things*, revised ed., Basic Books, 2013.
- **Progressive disclosure.** Show the most important options first and move rare ones to a secondary place. The closed Advanced section is a direct application. Source: Jakob Nielsen, [Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/), Nielsen Norman Group, 2006.
- **Recognition rather than recall, and visibility of system status.** Two of Nielsen's ten usability heuristics. Cards with paths let owners recognise the right option instead of remembering what four settings combine to. The status sentence keeps them informed. Source: Nielsen, [10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/), Nielsen Norman Group.
- **Good defaults.** Most people keep the defaults they are given, so defaults must be right. Per-item pages mark only what differs. Source: Nielsen, [The Power of Defaults](https://www.nngroup.com/articles/the-power-of-defaults/), Nielsen Norman Group, 2005.
- **The forms and wizards literature.** Ask questions in the order people think about them, and make each one count. Wizards suit novice or one-time tasks, and that is why the pattern uses numbered sections on settings pages but allows a real step-by-step flow for first-time setup. Sources: Luke Wroblewski, *Web Form Design: Filling in the Blanks*, Rosenfeld Media, 2008. Caroline Jarrett and Gerry Gaffney, *Forms that Work: Designing Web Forms for Usability*, Morgan Kaufmann, 2008. Nielsen Norman Group, [Wizards: Definition and Design Recommendations](https://www.nngroup.com/articles/wizards/). GOV.UK Service Manual, [Structuring forms](https://www.gov.uk/service-manual/design/form-structure).
- **Accessible by construction.** Choice cards are a radio group: one tab stop, arrow keys to move, the selection announced. Status never relies on colour alone. Sources: W3C, [WAI-ARIA Authoring Practices: Radio Group Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/radio/). W3C, [WCAG 2.2](https://www.w3.org/TR/WCAG22/), success criteria 1.4.1, 1.4.3 and 2.5.8.

## Install

You need [Claude Code](https://claude.com/claude-code) 2.1.275 or later.

**As a plugin (recommended, can update itself):**

```
/plugin install goal-first-design --marketplace innerpi/goal-first-design
```

Run it inside Claude Code. From a terminal, use `claude plugin install goal-first-design --marketplace innerpi/goal-first-design`.

To get new versions automatically, open `/plugin`, go to the **Marketplaces** tab, select `goal-first-design` and turn on auto-update. Claude Code then checks in the background during a session and loads the new version the next time it starts. Auto-update is off by default for marketplaces Anthropic does not run, so this step is needed once. To update by hand instead, run `claude plugin update goal-first-design@goal-first-design`.

Updates arrive only when a new version is released, not on every commit.

**As a plain skill (updates only when you run it again):**

```bash
curl -fsSL https://raw.githubusercontent.com/innerpi/goal-first-design/main/install.sh | bash
```

The installer downloads the tagged release into `~/.claude/skills/goal-first-design`. If you already have a copy, it moves the old one to `~/.claude/skill-backups/` with a date in its name instead of deleting it. To install the latest unreleased version, run it with `GOAL_FIRST_REF=main`.

To copy it by hand instead:

```bash
git clone https://github.com/innerpi/goal-first-design.git
mkdir -p ~/.claude/skills
cp -R goal-first-design/skills/goal-first-design ~/.claude/skills/
```

Use one method, not both, or Claude Code has two copies of the skill. If you used the installer before and switch to the plugin, move `~/.claude/skills/goal-first-design` out of that folder.

Restart Claude Code. To make it your default, add this line to `~/.claude/CLAUDE.md`:

```markdown
When building or redesigning a settings, admin or setup page, use the `goal-first-design` skill. Not for bug fixes.
```

## What's in this repo

```
.claude-plugin/                 Plugin and marketplace manifests
skills/goal-first-design/       The skill (this folder is what gets installed)
  SKILL.md                      Scope check, the six parts, layout order, checklist
  references/
    six-parts.md                Each part in depth: job, use, skip, mistakes
    page-types.md               Where the pattern fits and where it does not
    edge-cases.md               E1 to E17
    accessibility.md            Keyboard, screen reader, contrast, touch
    mockups.md                  How to build and check a clickable mockup
  examples/
    texts-tab-mockup-20261207-2209.html   The worked example
docs/                           The showcase site (GitHub Pages)
  archive/                      Earlier versions of the worked example
scripts/sync-mockup.sh          Copies the newest example to docs/mockup.html
evals/                          Test prompts and trigger tests
install.sh                      One-line installer
```

## How it was tested

Every test ran Claude Code headless (`claude -p`) in a fresh project, with and without the skill installed, 3 runs per case. Timed-out runs are reported separately, not counted as passes.

| Test | Result |
|---|---|
| Trigger: 18 requests, including 6 near-misses such as an API keys page and an owner's own email alerts | 18 of 18 correct, 54 of 54 runs |
| Behaviour: notification settings and booking reminders, checked against 7 written assertions | 40 of 42 with the skill, 21 of 42 without |
| Blind grading of those pages by a separate agent that did not know which used the skill | 8.8 out of 10 with the skill, 5.3 without |
| Should not apply: a bookings table and a bug fix | Skill never used. The bug fix kept the layout. |

Limits: the samples are small (3 runs each), the grader is the same model and its rubric mirrors the skill, the trigger runs loaded only project-level skills, and in all 3 API-keys runs Claude read SKILL.md without invoking it. The behaviour tests and grading ran on an earlier draft of the skill body, and every page built with the skill contained the phrase "There are 3 options", from a rule since removed, so the grader may have been able to tell those pages apart. Details, raw results and every page the agents built: [`evals/RESULTS-20261207-2141.md`](evals/RESULTS-20261207-2141.md).

## Credits

Designed by **Dan Goneau**. The pattern came out of redesigning the Texts tab in boothroll.com, then stress-testing the rule with an adversarial design review before writing it down.

Released under the [MIT License](LICENSE).
