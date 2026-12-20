# Changelog

All notable changes to ExileTools. The current version is in `VERSION` and shown at the bottom of the page.
Versioning: `0.x` = still being tested; `1.0.0` is released only when everything is complete and verified by the owner. After that: **major** = changed how it is used · **minor** = new feature · **patch** = bug fix.
Every pull request from `dev` to `main` bumps `VERSION` and adds an entry here.

## 0.0.1 — 2026-12-20

First pre-release, for the owner to test alone.

- New home page: choose a tool from a list of cards (Thai / English). The currency calculator now lives at its own page `currency/` with a "← All tools" link back. More tools can be added as more cards.
- Currency swap calculator for Divine (dv), Exalted (ex) and Chaos (c): enter what you hold and the in-game prices, and for each currency you could want it compares swapping directly with going through the third currency, shows which way gives more and by how much.
- You enter the in-game exchange prices yourself (1 Divine in Chaos, 1 Divine in Exalted and 1 Chaos in Exalted) with - / + buttons and a Clear all button. The page remembers the values and shows when you entered them. No prices are fetched from any website.
- On wide screens (900px and up) the page uses two columns: inputs on the left, results on the right, inside one card with a title bar.
- New single-screen layout (calculator style): amount and currency in one box, the three in-game prices below it, and the direct-versus-through comparison as the result. Works on phones. Currencies are written with full names (Divine, Exalted, Chaos). Currency icons and a decorative background (icons are embedded in the page).
- Thai (default) and English, with a language switch at the top right; the choice is remembered.
- Footer at the bottom of the page with the disclaimer, version and links.
- Production at `/` and a separate dev copy at `/dev/` marked with a DEV badge.
