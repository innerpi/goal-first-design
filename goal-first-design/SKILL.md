---
name: goal-first-design
description: Guided goal-first layout for admin settings or configuration pages. Use whenever you build, design, mock up or redesign a settings, setup or configuration page, tab or screen, especially one where a choice changes what someone else gets (a guest, staff member or customer), such as customer notifications, reminder or follow-up setup, automated texts or emails, sharing and privacy options, integrations or first-time setup. Also use when the user says "goal-first", "guided layout" or "make this goal-first", or asks to declutter a settings page full of checkboxes and dropdowns. Do not use for bug fixes, typo fixes or small changes to an existing page, and not for an owner's own notification preferences, data tables or lists, user management, audit logs, dashboards, marketing pages, store product pages or guest kiosk screens.
license: MIT
metadata:
  author: Dan Goneau
  version: 1.1.0
---

# Goal-first design for admin and settings pages

Most settings pages ask the owner to configure a system. A goal-first page asks what the owner wants to happen to someone else, shows what will actually happen, and checks the facts the owner would otherwise check by hand.

Core principle: **make the decision that changes the outcome the most prominent thing on the page, and show its result in the end user's terms.** Everything that does not change the outcome gets smaller, gets a sensible default, or moves out of the way. A setting the owner must understand before choosing is a design failure, not a documentation gap.

The worked example is the Texts tab example bundled with this skill, `examples/texts-tab-mockup-20261207-2209.html`: a redesign of the Texts tab in boothroll.com, which went from 15 equal-weight checkboxes and dropdowns across two tabs to one guided page. Copy its structure, not its look.

## Step 0: decide whether the pattern applies

Ask one question: **does a choice on this page change what a guest, staff member or customer gets?**

- Yes, and you are building a new page or doing a deliberate redesign: use the pattern.
- You are fixing a bug, a typo or making a small change to an existing page: keep its layout, finish the fix, and at most suggest the pattern in one sentence.
- The page is a data list or table, a dashboard, a store product page, a marketing page or a guest kiosk screen: do not use the pattern. Operator settings behind a lock or PIN do follow it.
- The page has no single decision with 2 or more different outcomes for the end user, only independent on/off toggles: use a plain grouped list of switches with one-line descriptions, even when others see the result.
- The page sets the owner's own notifications ("email me when someone books"): not this pattern. Use a plain toggle list grouped by event.
- The page mixes owner alerts with messages to end users: split it into two sections or pages, and use the pattern only for the end-user part.

Details for each page type, including partial fits (integrations, staff shift editors, onboarding, destructive actions), are in `references/page-types.md`. Read it when the page is not an obvious settings page.

## Step 1: find the outcome and the end user

Before drawing anything, write down:

1. **Who receives the result.** A guest, a staff member, a customer. Name them the way the product does.
2. **The decision that changes what they get.** Usually one question, such as "What should the text do?" or "How should reminders go out?"
3. **What the app can check itself.** Facts the owner now checks by hand or encodes as "only if..." settings: photos uploaded, link set, numbers collected, calendar connected.
4. **Whether it runs over time.** Scheduled sends, syncs, queues. If yes, the owner needs "did it work, and what is next".

If the existing page has many settings, sort each one into: outcome decision, secondary choice, checkable fact, timing, rare setting, or status. That sort is the redesign. Settings that turn out to be checkable facts disappear as controls and become ✓ / ! rows.

## Step 2: pick only the parts that fit

There are six parts. Use only the ones the page needs. Full use and skip rules, with examples, are in `references/six-parts.md`.

| Part | Use it when | Skip it when |
|---|---|---|
| 1. Numbered sections | The order of the sections matters (how, then what, then preview, then when) | Sections are independent. Use plain headings. |
| 2. Choice cards | The main decision has 2 to 4 options with different outcomes for the end user | 5+ options, wording-only differences or a plain on/off. Use a dropdown, segmented control or switch. |
| 3. Live preview | The end user receives or sees something that changes with the settings | Nothing visible results, or the preview would only repeat the settings |
| 4. ✓ / ! checks | The outcome depends on facts the app already knows | No such facts, or only one (show it inline next to its control) |
| 5. Status sentence + timeline | The thing runs over time on its own | It takes effect instantly, or the history is a long list (use a table) |
| 6. Timing sentence and Advanced | There is a schedule, or there are rarely changed settings | No time element, or only one or two rare settings (show them inline) |

Rules that apply across the parts:

- **One row of big cards per page.** A secondary choice uses smaller option buttons or a segmented control.
- **Each big card shows what the end user goes through**: icon, short title, one-line promise, and the path (text arrives, guest taps, lands on the album). Mark a card "Most popular" only when that is true.
- **Grey out an option the user can fix**, with the reason and a fix link. **Hide an option that can never apply** to this item or plan. Never hide an option because of a temporary problem. If no option works, replace the row with one sentence and a fix button. If the saved choice becomes unavailable, keep it selected and selectable (`references/six-parts.md` part 2).
- **The preview uses this item's real values** (real event name, real link, real count). A template filled with real values is fine. Ask before building a full rendering engine.
- **Checks state facts the app knows** (a count, a timestamp, a recorded consent), never a guess. Problems come first, each with what is wrong, what it affects and a fix link. Show passing checks too, so the owner sees what was checked.
- **The status sentence sits at the top and describes the saved settings**: what happened, why, what to do, and, if it retries, what happens after the last try. It has one primary fix button. Unsaved edits show as a separate "After you save: …" line under it, never by changing the status. Raw logs go behind a Details link.
- **A fix button that acts at once, outside Save, says what it does.** It asks first when it changes who can see something, such as making an album public.
- **Advanced is closed by default** and its header says how many of its settings differ from the business default. Never put anything in Advanced that can silently stop the outcome.
- **Read-only roles see the outcome**, not greyed-out controls (`references/page-types.md`).

## Step 3: lay out the page

Default order, dropping any part that does not fit:

1. Page title naming what and which level (business default vs this item). On a per-item page, each section or row that differs from the default says "Changed for this <item>" and has its own Reset.
2. Status sentence and timeline, if the thing runs over time.
3. Numbered sections: a gating choice if there is one, what it does (big cards), what the end user sees (preview with checks beside it), when (timing sentence).
4. Advanced, closed.
5. Save and Cancel, reachable without scrolling on long pages (sticky bar).

The outcome decision is the most prominent thing on the page. A small gating choice (on/off, channel, manual vs automatic) may come before it, kept compact (a segmented control or radio row, not big cards). Every section stays visible and editable. Numbers mark reading order, not a locked wizard, so a returning owner can change one thing and save.

## Step 4: show it as a clickable mockup

When proposing a page, build a real clickable HTML mockup, never ASCII art or a static picture. Choosing a card must update the preview, the checks and the "After you save" line, so the reviewer feels the cause and effect. Follow `references/mockups.md` for structure, sample data and how to save it. If the user asked for working code, build it in their stack and skip the standalone HTML mockup unless they ask for one.

## Step 5: check before handing back

- [ ] The outcome decision is the most prominent thing on the page. Any gating choice before it is compact, not big cards.
- [ ] Each big card shows the end user's path, not a setting name.
- [ ] No "only if..." dropdown remains for something the app can check itself.
- [ ] Nothing in Advanced can silently stop the outcome.
- [ ] Cards work by keyboard like radio buttons, status uses text and icons, not colour alone (`references/accessibility.md`).
- [ ] The page works at 375px wide with no sideways scroll.
- [ ] Fonts, colours, spacing and components come from the app's own design system, not from the example. Only the structure carries over.
- [ ] Edge cases are handled: empty state, loading, errors, power users, per-item vs default settings (`references/edge-cases.md`).

## Reference files

| File | Read it when |
|---|---|
| `references/six-parts.md` | Designing any of the six parts in detail |
| `references/page-types.md` | The page is not an obvious settings page, or only partly fits |
| `references/edge-cases.md` | Handling nested choices, two big decisions, defaults vs overrides, bulk edits, empty, loading, error, mobile, languages |
| `references/accessibility.md` | Building the cards, preview, timeline and Advanced in real code |
| `references/mockups.md` | Building the HTML mockup |
| `examples/texts-tab-mockup-20261207-2209.html` | You want to see every part working together. Copy its structure, not its look. |
