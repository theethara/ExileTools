"""Fetch reference prices from poe.ninja into rates.json (run by GitHub Actions about every 30 minutes).

- League: detected from poe.ninja (the first entry of the leagues list is the current challenge league).
  Set the LEAGUE environment variable to force a specific league.
- Follows poe.ninja's API guidelines: descriptive User-Agent with a contact, low request volume.
"""
import datetime, json, os, urllib.parse, urllib.request

BASE = "https://poe.ninja/poe2/api/economy"
UA = "ExileTools/0.0.1 (+https://github.com/theethara/ExileTools)"


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def current_league():
    forced = os.environ.get("LEAGUE", "").strip()
    if forced:
        return forced, forced
    leagues = get_json(BASE + "/leagues")
    if not leagues:
        raise SystemExit("poe.ninja returned no leagues")
    return leagues[0]["id"], leagues[0].get("name") or leagues[0]["id"]


league_id, league_name = current_league()
core = get_json(BASE + "/exchange/current/overview?type=Currency&league=" + urllib.parse.quote_plus(league_id))["core"]
if core.get("primary") != "divine":
    raise SystemExit("primary currency is not divine")
out = {
    "league": league_name,
    "dv_ex": core["rates"]["exalted"],
    "dv_c": core["rates"]["chaos"],
    "updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}
with open("rates.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(out)
