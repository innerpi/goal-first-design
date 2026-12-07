# Edge cases and failure modes

Codes E1 to E17 match the published showcase. Each entry says what goes wrong and what to do.

## Structure

**E1. Nested decisions (a choice inside a choice).** Show the follow-up question directly under the chosen card, only after it is chosen, as a normal control. Never put cards inside cards. If the inner choice also changes the outcome a lot, make it its own numbered section.

**E2. Two equally important decisions.** Make them two numbered sections, in the order the owner thinks of them (how before what). Use big cards for at most one; the other uses smaller option buttons. If the two are truly independent, they may belong on two pages or tabs.

**E3. Business defaults vs per-item settings.** The business-level page sets defaults with the same layout. Per-item pages show the same sections, prefilled from defaults, and mark what differs ("Changed for this album · Reset"). Name the level in the page title so the owner never guesses which one they are editing. Do not label every row "Business default"; mark only the rows that differ.

**E4. Power users who edit often.** The guided layout must not slow repeat edits. Every control is visible without clicking Next, the selected card is clear at a glance, Save is always reachable (sticky bar on long pages), and the keyboard works end to end. Do not add "Are you sure?" to routine changes. If the owner edits the same thing daily, put that control in the first section.

**E5. Very long pages.** More than about two screen heights means too much is on the page. Move rare settings to Advanced, or split into tabs. Keep the status sentence at the top so the outcome is visible without scrolling.

**E6. Pattern used everywhere by habit.** If a page has no outcome to show and no decision to explain, plain form controls are correct. Ask: "Does this page change what someone else experiences?" If no, use a simple form.

**E7. Too many steps on a card path.** If a card's path runs past about four steps, the options are too complex. Simplify the options before shrinking the text.

## States

**E8. Empty state (nothing set up yet).** Show the sections with sensible defaults already chosen and a status sentence saying what will happen if the owner saves now. Never show an empty page.

**E9. Loading.** Keep the layout. Show placeholders inside the cards and preview. Do not let content jump when data arrives.

**E10. Errors.** The status sentence states the problem in plain words and has a fix button. No raw error codes. A failure in a single check shows as a ! row, not a page-wide error.

**E11. Grey out vs hide.** Grey out with a reason when the owner can fix it. Hide when it can never apply. Never hide an option silently because of a temporary problem. If nothing is available, replace the row with one sentence and a fix button.

## People and scale

**E12. Read-only roles.** Show the outcome (status sentence, preview, the chosen option as text), not greyed-out controls. Grey means "you can fix this".

**E13. Bulk editing.** When one change applies to many items, preview one real sample and show the count and the exceptions: "Applies to 20 albums. 3 have problems · Review".

**E14. Multiple languages.** Preview in the language the end user receives. Leave room on cards for longer words; let titles wrap rather than truncate.

**E15. Phone width.** Test at 375px. Cards stack. The timeline scrolls sideways inside its box or collapses to "Last · Next". The preview shrinks or moves behind a button. The page itself never scrolls sideways.

## Scope

**E16. Bug fix or small change on an old page.** Keep the layout. Make the fix. Suggest the pattern in one sentence if it would help. Never redesign a page while fixing a typo.

**E17. The preview is expensive to build.** A template filled with real values is enough. Ask before building a rendering engine, and say what it would cost.
