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

**Order rule:** see SKILL.md Step 3. In the example, a compact "Automatically / I'll send it myself / Don't text" row comes before the big outcome cards.

**Skip when** the sections are independent (order does not matter). Use plain section headings instead.

**How:**
- Phrase each heading as the question the owner is answering: "How should this text go out?", "What should the text do?", "What guests will see", "When".
- No Next buttons on a settings page. Numbers mark reading order only (SKILL.md Step 3).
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

**Around the row:** see SKILL.md Step 2. Two rows of big cards make two decisions compete for attention. "Most popular" needs usage data.

**Grey out vs hide:** the rule is in SKILL.md Step 2. Greyed options are ones the owner could unlock (missing link, private album, missing permission). A hidden option looks to the owner like a feature that is gone.

**When the saved choice becomes unavailable** (for example, the album went private after the owner chose a photo option):
- Keep it selected and selectable. Show its reason and fix link, but do not grey it out.
- The status sentence explains the hold: "On hold: this album is private."
- Make the option that already works the primary fix: "Switch to the review text". It changes the draft, so the owner still saves. The fix for the blocked option comes second: "Make album public…".
- Other unavailable options stay greyed out, each with its reason and a fix link.

**If the card path grows past about four steps**, the options are too complex. Simplify the options before shrinking the text.

**Common mistakes:** cards for a choice of wording; cards inside cards; a "Most popular" badge with no data; hiding an option that is only temporarily unavailable. Do not use choice cards to gate reviews (sending only happy customers to a public review site), because Google's review policy forbids selectively soliciting positive reviews.

---

## 3. Live preview of what the end user sees

**Job:** close the gap between "what I set" and "what they get" without the owner sending a test to themselves.

**Use when** the output is something a person receives or looks at (text message, email, booking page, reminder, printed layout, kiosk screen) and it changes with the settings.

**Skip when** the result has no visual form (a sync schedule, a permission), or the preview would only repeat the settings back in a box. A preview must show something the owner cannot already see on the page.

**How:**
- Use this item's real values (SKILL.md Step 2). A static sample image is not a preview.
- When you ask about a full rendering engine, say what it would cost. It can cost more than the page.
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
- Each row states a fact the app actually knows: a count ("118 photos uploaded"), a timestamp ("Last upload Dec 5 at 11:48 PM"), a recorded consent ("42 guests agreed to texts"). Never a guess such as "Photos are probably ready".
- List every real check. Do not pad the list or drop real checks to make it look tidy.
- Place the checks beside the preview. Together they answer "what will they get, and will it work".

**What disappears:** in the Texts tab example bundled with this skill, three dropdowns ("If the album has no photos", "If the album is private", "If the album has a password") became check rows and a greyed card with a reason.

---

## 5. Status sentence and timeline

**Job:** answer "did it work, and what is next" in one glance, at the top of the page.

**Use when** the thing runs over time on its own: scheduled sends, syncs, print queues, rollouts.

**Skip when** the setting takes effect instantly and has no history, or the history is a long list of similar events. Use a table with filters for that.

**How:**
- One banner sentence in plain words: what happened, why, and what to do. Example: "On hold: this album is private. Photos + review needs a public album, so nothing has gone out."
- If it retries, say how many tries are left and what happens after the last one: "2 tries left: Dec 8 and Dec 9 at 10:00 AM ET. If the album is still private after that, no texts go out."
- The status reflects every saved choice, including off. It does not change while the owner edits. The separate "After you save" line under it shows what the unsaved edits will do: "After you save: Ready: the text goes to 42 guests on Dec 8 at 10:00 AM ET." Hide that line when there are no unsaved edits.
- A fix button that changes who can see something asks first and says who will see what: "Make the album public? Anyone with the link will be able to see all 118 photos."
- When the problem is fixed, the banner turns to a ready sentence: "Ready: the review text goes to 42 guests on Dec 8 at 10:00 AM."
- A short timeline of the scheduled events below it, with a date, a time and a state for each. Every state has its own word and its own icon: done, held or skipped, next, pending. Same colours mean the same thing everywhere.
- On phones, collapse the timeline to "Last: held Dec 7 · Next: Dec 8".

---

## 6. Timing sentence and a closed Advanced section

**Timing**

- Use when there is a schedule. Write it as one sentence with the changeable parts marked: "Sends **1 day** after the event at **10:00 AM**", plus a Change button.
- If the mode changes the timing ("I'll send it myself"), change the sentence: "Sends when you press Send now, or at a time you schedule".
- Skip when there is no time element.

**Advanced**

- Use for settings that are rarely changed or only matter to some owners (notice emails, who gets failure emails, unlock codes).
- Closed by default, with a header that counts its changed settings (SKILL.md Step 2): "1 setting changed for this event" or "Same as your defaults".
- If there are only one or two such settings, show them inline at the bottom instead.
- If turning a setting off means the end user gets nothing, it belongs in the main flow or in the checks, not in Advanced.
