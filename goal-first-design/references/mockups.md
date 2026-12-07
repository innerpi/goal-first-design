# Building the mockup

When proposing a goal-first page, show a real clickable HTML mockup. A reviewer judges cause and effect (pick a card, watch the preview and status change) far better than a static picture or ASCII sketch.

## Before you build

1. **Read the app's design.** Find its fonts, colours, spacing, radius and components (CSS variables, Tailwind config, theme file, component library). The mockup uses them. Do not copy the look of the example.
2. **Collect real values** for one item: its name, the end user count, links, dates, the facts the checks will show. Use clearly fake contact details (`owner@example.com`, `555-0100`), never a real person's.
3. **Write the sort** from SKILL.md Step 1: outcome decision, secondary choice, checkable facts, timing, rare settings, status.

## Structure

One self-contained `.html` file: inline CSS and JS, web fonts from a CDN if the app uses them, no build step. It must open by double-click.

Sections, in order, dropping those that do not fit:

1. Page title (with the level: business default or this item)
2. Status sentence and timeline
3. Numbered sections with the secondary choice, the big cards, the preview with checks beside it, and the timing sentence
4. Advanced, closed
5. Save and Cancel

## What must work when clicked

- Choosing a card updates the preview, the status sentence and anything else that depends on it.
- A greyed card does nothing on click and shows its reason and fix link.
- An "off" choice (such as "Don't text") collapses the later sections and shows a one-sentence result.
- Advanced opens and closes.
- The cards work by keyboard (see `accessibility.md`).

Keep the state in a small object and re-render from it. Do not wire each control to edit the DOM of every other control.

## Show more than the happy path

Start the mockup in the most instructive real state, usually one with a problem: in the example, the album is private, so two cards are greyed, one check shows !, and the status sentence explains what to do. A mockup that only shows "all good" hides the most important design work.

## Check it

1. Open it at desktop width and at 375px. No sideways scroll.
2. Click every card, toggle every option, open Advanced.
3. Tab through it with the keyboard.
4. Take a screenshot at both widths to include with the proposal. A headless browser works for desktop:
   `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --screenshot=out.png --window-size=1280,2400 file:///path/to/mockup.html`

   Headless Chrome will not make a window narrower than about 500px, so a 375px screenshot taken that way is really a cropped 500px layout. For phone width, load the mockup in a 375px-wide `<iframe>` inside a small host page, screenshot the host page at a wider window, and crop to the iframe. Or use Playwright or Puppeteer with a 375px viewport.

## Save it

Save the mockup next to the project's other design files. Never overwrite an earlier mockup: put the date and time in the file name (`texts-tab-mockup-20261207-1430.html`) so every version stays comparable.
