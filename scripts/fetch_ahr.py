"""Download raw America's Health Rankings state measure pages to data/raw/ahr/<CODE>.html.

Each page embeds the state values as JSON; the notebook parses them. Measure codes are the part of the
AHR measure URL after /measure/. Run from the repo root: python scripts/fetch_ahr.py
Not downloaded on purpose (too close to the outcome): mental_distress, Depression_a, Physical_distress.
"""
import urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "ahr"; OUT.mkdir(parents=True, exist_ok=True)
CODES = ["MHP", "Smoking", "Sedentary", "Obesity", "Diabetes", "CVD", "YPLL"]
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

for code in CODES:
    req = urllib.request.Request(f"https://www.americashealthrankings.org/explore/annual/measure/{code}/state/ALL", headers=UA)
    try:
        resp = urllib.request.urlopen(req)
    except urllib.error.HTTPError as e:      # older urllib does not follow 308 redirects
        if e.code != 308: raise
        resp = urllib.request.urlopen(urllib.request.Request(urllib.parse.urljoin(req.full_url, e.headers["Location"]), headers=UA))
    (OUT / f"{code}.html").write_bytes(resp.read())
    print("saved", OUT / f"{code}.html")
