Superseded by [RESULTS-20261207-2141.md](RESULTS-20261207-2141.md).

# Test results

Tested on 2026-12-07 with Claude Opus 5.5 in Claude Code. Every test used a fresh agent that had never seen the skill.

## 1. Behaviour tests

Each agent got the skill's name and description, as Claude Code lists installed skills, plus a real task. It decided on its own whether to open the skill. Prompts are in [`evals.json`](evals.json). The agents' outputs are in [`outputs/`](outputs/).

| Test | Should apply? | Used the skill? | Result |
|---|---|---|---|
| Notification settings page for a hair salon (Studio Fern) | Yes | Yes | Pass |
| Booking-reminder setup for a dog-grooming location (Pawsome Downtown) | Yes | Yes | Pass |
| Bookings table with filters and bulk "mark paid" | No | No | Pass |
| Bug fix: "Hours before" dropdown does not save | No | No | Pass |

What the two "apply" mockups did that matters:

- **Outcome first.** Both lead with the decision that changes what the client or customer gets, as one row of three big cards, each showing the end user's path.
- **Checks replace "only if" settings.** The salon page removed "only text if the client has a mobile number" as a setting. The app now checks each client and shows "168 of 214 clients have a mobile number". The grooming page turned "no texting number" and "no booking page" into ! rows with fix links, and greyed out the options they block, with a reason.
- **Real values.** Previews used the salon's and location's own name, counts and a sample booking.
- **Status at the top** with one plain sentence and a fix button ("Texts are on hold while your texting number waits for approval").
- **Advanced closed**, holding only settings that cannot stop messages going out.
- **Accessible cards** built as radio groups, and both pages checked at 375px with no sideways scroll.

The two "do not apply" tests:

- **Bookings table:** a plain table with filters, search and a bulk "Mark as paid" bar. No cards, steps or preview.
- **Bug fix:** a two-line fix (Save wrote `hours`, load read `hoursBefore`). The layout was left untouched.

For comparison, the same two "apply" prompts were run without the skill. Those agents also built reasonable pages, and the salon one had a status banner for the pending texting number. Neither led with choice cards showing the end user's path, neither gathered the facts the app can check into a ✓ / ! list, and neither had a closed Advanced section.

## 2. Trigger tests

The skill was installed for real (in a project's `.claude/skills/` folder) and Claude Code was run headless (`claude -p`) on 12 realistic requests, twice each. A request counts as triggered if Claude invoked the skill. Script: [`scripts/trigger_test.py`](scripts/trigger_test.py). Raw results: [`trigger-results-20261207-1115.json`](trigger-results-20261207-1115.json).

**12 of 12 requests behaved correctly.**

| Request | Should trigger | Triggered |
|---|---|---|
| Design notification settings for a salon app (12 checkboxes today) | Yes | 2 of 2 |
| Booking reminder setup screen per location | Yes | 2 of 2 |
| "Make the review request settings goal-first, like the Texts tab" | Yes | 1 of 1 (1 run timed out) |
| Redesign the Sharing settings tab, mockup first | Yes | 2 of 2 |
| New staff shift reminders admin page | Yes | 2 of 2 |
| First-time setup for a kiosk venue (operator screens) | Yes | 2 of 2 |
| Fix: Save on notifications page does not keep quiet hours | No | 0 of 1 (1 run timed out) |
| Change a label and fix a typo on the reminder settings page | No | 0 of 2 |
| Build the bookings table page | No | 0 of 2 |
| Landing page for a photo booth business | No | 0 of 2 |
| Analytics dashboard | No | 0 of 2 |
| Bigger buttons on the guest kiosk start screen | No | 0 of 2 |

Two of the 24 runs hit the 4-minute limit before Claude chose a tool. Both are counted in the table as shown.

## Change made after testing

Both "apply" agents found that headless Chrome cannot render narrower than about 500px, so their first 375px screenshots were wrong. `references/mockups.md` now explains how to take a true 375px screenshot.
