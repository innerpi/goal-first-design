# Page types: when the pattern fits

The test: **does a choice on this page change what someone else experiences?** If no, plain form controls are correct, and adding cards or steps only slows people down.

**Scope rule.** The pattern applies to new pages and deliberate redesigns. During a bug fix, a typo fix or a small change, keep the existing layout and finish the fix. Then suggest the pattern in one sentence if it would help, and stop there. Redesigning a page nobody asked you to redesign breaks trust and hides the fix in a large diff.

| Page type | What to use |
|---|---|
| Settings page with one big decision (automated texts, reminders, notifications, sharing, follow-ups) | The full pattern. This is its home. |
| Owner's own notifications ("email me when someone books") | Not this pattern. A plain toggle list grouped by event. |
| Mixed page (owner alerts plus messages to end users) | Split it into two sections or two pages. Apply the pattern only to the end-user part. The owner alerts use a plain toggle list. |
| Simple settings form (a few independent toggles) | None of the structure. A plain grouped list of switches with one-line descriptions. Add a closed Advanced section only if there are several rare settings. |
| Integration settings (API key, sync, field mapping) | Only the ✓ / ! checks ("Connected", "Last sync failed: token expired · Reconnect") and a status sentence for the sync. No choice cards, no timeline unless sync runs on a schedule the owner cares about. |
| Record editor (staff shift, a single booking, a product) | Plain form. No steps, no preview unless it shows something the user cannot already see on the form. |
| Data list or table (bookings, photos, staff, orders) | Not this pattern. Use filters, search, sorting and bulk actions. The detail page for one row may use the pattern if it has an outcome decision. |
| User management (roles, invites) | Not this pattern. Use a table with filters. |
| Audit log | Not this pattern. Use a table with filters. |
| Dashboard | Not this pattern. Use normal dashboard practice. A settings page linked from the dashboard may follow it. |
| Store product page | Not this pattern. The store theme's own variant picker is correct. |
| Marketing or landing page | Not this pattern. |
| Guest kiosk screen | Not this pattern. Guests are the end users and should see outcomes, never settings. Operator settings behind a lock or PIN do follow it. |
| First-time setup or onboarding | Numbered sections can become a real step-by-step flow here (one step per screen is fine, since it runs once). Use choice cards for the first big decision and the ✓ / ! checks as a "you're ready" list at the end. |
| One-off confirm dialog | One sentence of consequence and two buttons. Show a preview only if it helps ("This text goes to 42 guests:" plus the message). |
| Destructive action (delete, cancel event, refund) | A "what will happen" list (what is removed, who is told, what cannot be undone), then a typed or held confirmation. Never a choice card. Place destructive actions at the bottom of the page, outside Advanced, styled as danger. |
| Read-only view of the same settings | Show the outcome: the status sentence, the preview and the chosen option as text. No greyed-out controls. Grey means "you can fix this", which is false for a read-only role. |

## Phone screens

The pattern works on phones when it stacks:

- Big cards become full-width rows with icon, title and promise. The path collapses to one line ("Text → review page → Google") or opens on tap.
- The preview sits below the choice, or behind a Preview button.
- The status area shows the sentence and the next step only.
- Save stays reachable in a sticky bar.

## Look vs structure

The pattern covers structure only: order, which decision comes first, preview, checks, status, defaults. Fonts, colours, spacing, corner radius, icons and components follow the app's own design system. Never copy the look of the example into another product.
