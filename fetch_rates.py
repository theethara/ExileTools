"""Fetch reference prices from poe.ninja into rates.json (run by GitHub Actions about every 30 minutes).

- Leagues: the current challenge league (first entry of poe.ninja's leagues list) and its Hardcore version.
- Follows poe.ninja's API guidelines: descriptive User-Agent with a contact, low request volume.
"""
import datetime, json, urllib.error, urllib.parse, urllib.request

BASE = "https://poe.ninja/poe2/api/economy"
UA = "ExileTools/0.0.1 (+https://github.com/theethara/ExileTools)"


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def rates_for(league):
    core = get_json(BASE + "/exchange/current/overview?type=Currency&league=" + urllib.parse.quote_plus(league["id"]))["core"]
    if core.get("primary") != "divine":
        raise ValueError("no Divine price for " + league["id"])
    return core["rates"]["exalted"], core["rates"]["chaos"]


leagues = get_json(BASE + "/leagues")
if not leagues:
    raise SystemExit("poe.ninja returned no leagues")
softcore = leagues[0]
hardcore = next((l for l in leagues if l["id"] == "HC " + softcore["id"]), None)

out = {"updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "leagues": []}
for kind, league in (("softcore", softcore), ("hardcore", hardcore)):
    if league is None:
        continue
    try:
        dv_ex, dv_c = rates_for(league)
    except (ValueError, urllib.error.URLError, KeyError) as e:
        if kind == "softcore":
            raise SystemExit("softcore prices failed: %s" % e)   # keep the previous rates.json
        print("skip hardcore:", e)
        continue
    out["leagues"].append({"id": league["id"], "name": league.get("name") or league["id"], "kind": kind, "dv_ex": dv_ex, "dv_c": dv_c})

with open("rates.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(out)
