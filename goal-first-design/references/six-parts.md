# The six parts

Each part has a job, a rule for when to use it, a rule for when to skip it, and the mistakes agents make most often. Use only the parts the page needs. A page with two of the six is still goal-first if the outcome decision is the most prominent thing on it.

Contents:
1. Numbered sections
2. Choice cards for the main decision
3. Live preview of what the end user sees
4. ✓ / ! checks
5. Status sentence and timeline
6. Timing sentence and a closed Advanced section

---

## 1. Numbered sections

**Job:** tell a first-time owner where to start and in what order to think.

**Use when** the sections depend on each other in an order. The usual order is: a gating choice if there is one, what it does, what the end user sees, when.

**Order rule:** The outcome decision is the most prominent thing on the page. A small gating choice (on/off, channel, manual vs automatic) may come before it, kept compact (a segmented control or radio row, not big cards). In the example, section 1 is a compact "Automatically / I'll send it myself / Don't text" row and section 2 is the big outcome cards.

**Skip when** the sections are independent (order does not matter). Use plain section headings instead.

**How:**
- Phrase each heading as the question the owner is answering: "How should this text go out?", "What should the text do?", "What guests will see", "When".
- Every section stays visible and editable. Numbers mark reading order, not a locked wizard. No Next buttons on a settings page.
- If the list of sections keeps growing, the page is probably doing two jobs. Split it, or move the tail into Advanced. Do not pad or cut sections to hit a number.
- If an early choice turns the whole thing off ("Don't text"), collapse the later sections and show one sentence about the result ("Guests who left a phone number won't hear from you").

**Common mistakes:** wrapping a simple form in numbered steps; adding a step just to hold one field; turning a settings page into a click-through wizard (that is right only for first-time onboarding, see `page-types.md`).

---

## 2. Choice cards for the main decision

**Job:** make the one decision that changes the end user's outcome impossible to miss, and show the difference between options instead of naming it.

**Use when** one decision changes what the end user experiences, it has 2 to 4 options, and the difference is easier to show than to name.

**Skip when:**
- Options only change wording, a number or a format: use a dropdown, segmented control or text field.
- There are 5 or more options: use a dropdown or searchable list, with a short description under the chosen value.
- The choice is a plain on/off: use a switch.

**Anatomy of a card:**
- Icon.
- Short title (2 to 4 words): "Photos + review".
- One-line promise in the end user's terms: "Guests get their photos and a link to leave a Google review."
- The path: what the end user goes through, step by step, ending at the outcome. Branches are fine ("Photos ready → album", "Not ready yet → coming-soon page").
- A Choose / Selected label at the bottom.

**Around the row:**
- Say "There are N options" above the row, with one line on what differs ("Each one sends guests down a different path").
- One row of big cards per page. A secondary choice (such as how it goes out) uses smaller option buttons. Two rows of big cards make two decisions compete for attention.
- Mark a card "Most popular" only when usage data says so.

**Grey out vs hide:**
- Grey out an option the owner could unlock (missing link, private album, missing permission). Say why and how to fix it in one line, with a fix link.
- Hide an option that can never apply to this item or this plan.
- Never grey out everything. If no option works, replace the row with one sentence and a fix button.
- Never hide an option because of a temporary problem. The owner will think the feature is gone.

**If the card path grows past about four steps**, the options are too complex. Simplify the options before shrinking the text.

**Common mistakes:** cards for a choice of wording; cards inside cards; a "Most popular" badge with no data; hiding an option that is only temporarily unavailable. Do not use choice cards to gate reviews (sending only happy customers to a public review site), because Google's review policy forbids selectively soliciting positive reviews.

---

## 3. Live preview of what the end user sees

**Job:** close the gap between "what I set" and "what they get" without the owner sending a test to themselves.

**Use when** the output is something a person receives or looks at (text message, email, booking page, reminder, printed layout, kiosk screen) and it changes with the settings.

**Skip when** the result has no visual form (a sync schedule, a permission), or the preview would only repeat the settings back in a box. A preview must show something the owner cannot already see on the page.

**How:**
- Use this item's real values: the real event name, real link, real business name, real count. A static sample image is not a preview.
- A template filled with real values is enough. Ask before building a full rendering engine, and say what it would cost. It can cost more than the page.
- Update the preview as soon as a choice changes. In the example, choosing a card changes the text message and the page the guest lands on.
- Show the whole journey when it has more than one screen (the text, then the page it opens).
- Offer "Edit the wording" from the preview when wording is editable.
- For bulk edits, preview one real sample and state the count ("Applies to 20 albums. 3 have problems").
- Preview in the language the end user will receive.

---

## 4. ✓ / ! checks

**Job:** replace "only send if..." settings with the app checking those facts and showing the result.

**Use when** success depends on facts the app already knows: photos uploaded, link set, phone numbers collected, calendar connected, printer online.

**Skip when** there are no such facts, or only one. Show a single condition inline, next to the control it blocks.

**How:**
- Each row: a mark (✓ or !), a short bold fact ("Album is private"), and one line on what it affects ("Photo links can't open, so the photo options are turned off. The review text still works.").
- Every ! row has a fix link.
- Sort problems first. Keep the passing rows so the owner sees what was checked.
- List every real check. Do not pad the list or drop real checks to make it look tidy.
- Place the checks beside the preview. Together they answer "what will they get, and will it work".

**What disappears:** in the Texts tab example bundled with this skill, three dropdowns ("If the album has no photos", "If the album is private", "If the album has a password") became check rows and a greyed card with a reason.

---

## 5. Status sentence and timeline

**Job:** answer "did it work, and what is next" in one glance, at the top of the page.

**Use when** the thing runs over time on its own: scheduled sends, syncs, print queues, rollouts.

**Skip when** the setting takes effect instantly and has no history, or the history is a long list of similar events. Use a table with filters for that.

**How:**
- One banner sentence in plain words: what happened, why, and what to do. Example: "Nothing has gone out yet: this album is private." followed by "Pick Google review below and the next send on Dec 8 will ask the 42 guests for a review."
- One fix button in the banner.
- The status sentence must reflect every choice on the page, including off.
- Status describes the saved settings. Unsaved edits show as "After you save: …".
- When the problem is fixed, the banner turns to a ready sentence: "Ready: the review text goes to 42 guests on Dec 8 at 10:00 AM."
- A short timeline of the scheduled events below it, with a date, a time and a state for each: done, skipped, next, pending. Same colours mean the same thing everywhere, and each state also has a word and an icon.
- Raw logs go behind a Details link, never on the page by default.
- On phones, collapse the timeline to "Last: skipped Dec 7 · Next: Dec 8".

---

## 6. Timing sentence and a closed Advanced section

**Timing**

- Use when there is a schedule. Write it as one sentence with the changeable parts marked: "Sends **1 day** after the event at **10:00 AM**", plus a Change button.
- If the mode changes the timing ("I'll send it myself"), change the sentence: "Sends when you press Send now, or at a time you schedule".
- Skip when there is no time element.

**Advanced**

- Use for settings that are rarely changed or only matter to some owners (notice emails, who gets failure emails, unlock codes).
- Closed by default.
- Its header says whether anything inside differs from defaults: "This album differs from your defaults in 1 place · Reset".
- If there are only one or two such settings, show them inline at the bottom instead.
- Never put anything in Advanced that can silently stop the outcome. If turning it off means the end user gets nothing, it belongs in the main flow or in the checks.
