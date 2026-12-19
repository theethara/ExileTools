# ExileTools

Currency swap calculator for Path of Exile 2 (Divine / Exalted / Chaos): enter what you hold and the exchange prices you see in game, and it tells you which swap gives you the most.

- Prod: https://theethara.github.io/ExileTools/
- Dev: https://theethara.github.io/ExileTools/dev/

ExileTools is a fan-made tool. It is not affiliated with or endorsed by Grinding Gear Games. Path of Exile is a trademark of Grinding Gear Games.

Currency icons are property of Grinding Gear Games (taken from poe.ninja) and are embedded in `index.html`. If Grinding Gear Games asks for them to be removed, they will be.

## Branches

| branch | purpose | URL |
|---|---|---|
| `main` | production (what players use) | `/` |
| `dev` | try changes before release | `/dev/` |

Flow: commit to `dev` → check `/dev/` → open a pull request `dev` → `main` → merge to release. Do not push to `main` directly.

## Versions

Current version: see `VERSION`. History: see [CHANGELOG.md](CHANGELOG.md). Each PR from `dev` to `main` bumps `VERSION` and adds a changelog entry in the same PR.

## How it deploys

`.github/workflows/deploy.yml` builds one site from both branches (main at `/`, dev at `/dev/`), fetches fresh prices from poe.ninja into `rates.json` (not committed), and publishes to GitHub Pages. It runs on every push to `main` or `dev` and every 15 minutes. Change the league with `LEAGUE` in that file.
