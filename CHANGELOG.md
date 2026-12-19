# Changelog

All notable changes to ExileTools. The current version is in `VERSION` and shown at the bottom of the page.
Versioning: `0.x` = still being tested; `1.0.0` is released only when everything is complete and verified by the owner. After that: **major** = changed how it is used · **minor** = new feature · **patch** = bug fix.
Every pull request from `dev` to `main` bumps `VERSION` and adds an entry here.

## 0.0.1 — 2026-12-20

First pre-release, for the owner to test alone.

- Currency swap calculator for Divine (dv), Exalted (ex) and Chaos (c): enter what you hold and it shows which swap gives the most, either directly or through the third currency, with the value change against the reference price.
- Shows whether swapping in a loop (for example dv → c → ex → dv) makes a profit, when the in-game prices disagree with each other.
- Reference prices load automatically from poe.ninja about every 30 minutes. You can pick the league: the current Softcore league or its Hardcore version (detected automatically, your choice is remembered). The page shows when the prices were last fetched and refreshes them by itself (no reload button). A link opens the selected league's page on poe.ninja so the prices can be compared. On wide screens (900px and up) the page uses two columns: inputs on the left, results on the right. In-game exchange prices and the per-swap spread (%) can be entered by hand.
- New single-screen layout (calculator style): amount and currency at the top, a clear recommendation with result cards right below, in-game prices and spread tucked in a collapsible section. Works on phones. Currencies are written with full names (Divine, Exalted, Chaos). Currency icons and a decorative background (icons are embedded in the page).
- Thai (default) and English, with a language switch at the top right; the choice is remembered.
- Footer at the bottom of the page with the disclaimer, credits, version and links.
- Production at `/` and a separate dev copy at `/dev/` marked with a DEV badge.
