# Accessibility

The pattern adds custom-looking controls (cards, timelines, a collapsible section). Each one must behave like the plain control it replaces. Build on native elements first; add ARIA only where no native element fits.

## Choice cards are a radio group

Recommended build: native `<input type="radio">` elements inside a `<fieldset>` with a `<legend>`, styled as cards:

```html
<fieldset class="cards">
  <legend>What should the text do? There are three options.</legend>
  <label class="card">
    <input type="radio" name="goal" value="review" checked>
    <span class="card-title">Google review</span>
    <span class="card-promise">Ask guests for a review only.</span>
    <!-- path, icon -->
  </label>
  <label class="card is-unavailable">
    <input type="radio" name="goal" value="photos" disabled aria-describedby="photos-why">
    <span class="card-title">Send their photos</span>
    <span id="photos-why" class="card-why">Not available: this album is private. <a href="#album-privacy">Make it public</a></span>
  </label>
</fieldset>
```

Native radios give you, for free: one tab stop for the group, arrow keys to move and select, Space to select, and the selected state announced.

Attach the "why unavailable" text with `aria-describedby` only to unavailable options. Available options get no reason text.

Fallback, only if native radios cannot be used: follow the WAI-ARIA Authoring Practices radio group pattern: `role="radiogroup"` with a label, `role="radio"` and `aria-checked` on each card, a roving `tabindex` (only the checked card, or the first card, has `tabindex="0"`), and arrow keys that move focus and selection.

**Unavailable cards.** A natively `disabled` radio is skipped by the keyboard, so its reason is easy to miss. Make sure the reason is readable without focusing the card: keep it as visible text, and repeat it in a short note under the group ("Two options are unavailable because this album is private. Make it public"). In a custom build, use `aria-disabled="true"` instead, keep the card focusable, and point `aria-describedby` at the reason.

## Status, checks and timeline

- Never use colour alone. Every state has a word and an icon: "Skipped", "Next", "Sent", ✓, !.
- Mark up checks and the timeline as lists (`<ul>`, `<ol>`), so screen readers announce the count.
- Put the status sentence in a region with `aria-live="polite"` if it changes when the owner picks a card, so the change is announced once.
- Fix links say what they fix ("Make the album public"), not "Click here".

## Preview

- The preview is a picture of someone else's screen. Give it a heading ("What guests will see") and make the message text real text, not an image.
- When the preview changes after a choice, do not move focus to it.

## Advanced and Change

- Use `<details>` and `<summary>` for Advanced, or a `<button aria-expanded>` that controls the section.
- The "differs from your defaults" note sits inside the summary so it is read before opening.
- Change buttons are real `<button>` elements.

## Contrast, size and motion

- Text contrast at least 4.5:1 (WCAG 2.2, success criterion 1.4.3). Greyed cards must keep their reason text at full contrast; only the card body dims.
- Touch targets at least 24 by 24 CSS pixels (WCAG 2.2, 2.5.8), and larger for guest-facing touch screens.
- Respect `prefers-reduced-motion` for card hover lifts and transitions.

## Test

1. Tab through the whole page without a mouse. Every control is reachable in reading order, and focus is always visible.
2. Use arrow keys in the card group.
3. Zoom to 200% and check nothing overlaps.
4. Turn on a screen reader (VoiceOver: Cmd+F5) and listen to the card group, one unavailable card, and the status sentence after a change.
