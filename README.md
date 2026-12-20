# ExileTools

Tools for Path of Exile 2. Current tool: a currency swap calculator (Divine / Exalted / Chaos): enter what you hold and the exchange prices you see in game, and it tells you which swap gives you the most. More tools may be added.

- Prod: https://theethara.github.io/ExileTools/
- Dev: https://theethara.github.io/ExileTools/dev/

ExileTools is a fan-made tool. It is not affiliated with or endorsed by Grinding Gear Games. Path of Exile and its artwork are the property of Grinding Gear Games.

Currency icons are artwork of Grinding Gear Games, embedded in `index.html`. If Grinding Gear Games asks for them to be removed, they will be.

## Branches

| branch | purpose | URL |
|---|---|---|
| `main` | production (what players use) | `/` |
| `dev` | try changes before release | `/dev/` |

Flow: commit to `dev` → check `/dev/` → open a pull request `dev` → `main` → merge to release. Do not push to `main` directly.

## Versions

Current version: see `VERSION`. History: see [CHANGELOG.md](CHANGELOG.md). Each PR from `dev` to `main` bumps `VERSION` and adds a changelog entry in the same PR.

## How it deploys

`.github/workflows/deploy.yml` builds one site from both branches (main at `/`, dev at `/dev/`) and publishes it to GitHub Pages on every push to `main` or `dev`. The site is static: `index.html` is the home page (tool list) and each tool is its own folder with an `index.html` (currently `currency/`); there are no prices fetched from anywhere. You enter the in-game exchange prices yourself, and the page remembers them and when you entered them (in your browser only).
