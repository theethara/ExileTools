"""ดึงราคากลางจาก poe.ninja ลง rates.json (GitHub Actions รันทุก ~15 นาที) · เปลี่ยนลีก: ตั้ง LEAGUE ใน .github/workflows/rates.yml"""
import datetime, json, os, urllib.parse, urllib.request

LEAGUE = os.environ.get("LEAGUE", "Conquerors of Wraeclast")
URL = "https://poe.ninja/poe2/api/economy/exchange/current/overview?type=Currency&league=" + urllib.parse.quote_plus(LEAGUE)

req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    core = json.load(r)["core"]
if core.get("primary") != "divine":
    raise SystemExit("primary currency is not divine")
out = {
    "league": LEAGUE,
    "dv_ex": core["rates"]["exalted"],
    "dv_c": core["rates"]["chaos"],
    "updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}
with open("rates.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(out)
