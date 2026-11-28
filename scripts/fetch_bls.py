"""Download raw 2025 state unemployment-rate series (BLS LAUS, not seasonally adjusted) via API v1.

Saves the untouched API responses to data/raw/bls_laus_2025.json (a list of responses). No key needed
(v1 limits: 25 series/query, 25 queries/day). The flat files at download.bls.gov return 403 to scripts.
Series ID: LAUST + 2-digit FIPS + 0000000000 + 03 (unemployment rate). Transformation happens in the notebook.
Run from the repo root: python scripts/fetch_bls.py
"""
import json, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIPS = [1,2,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,
        40,41,42,44,45,46,47,48,49,50,51,53,54,55,56,72]   # 50 states + DC + PR
responses = []
for i in range(0, len(FIPS), 25):
    body = json.dumps({"seriesid": [f"LAUST{f:02d}0000000000003" for f in FIPS[i:i+25]],
                       "startyear": "2025", "endyear": "2025", "annualaverage": True}).encode()
    req = urllib.request.Request("https://api.bls.gov/publicAPI/v1/timeseries/data/", body,
                                 {"Content-Type": "application/json"})
    res = json.load(urllib.request.urlopen(req))
    if res.get("status") != "REQUEST_SUCCEEDED":
        raise SystemExit(res.get("message"))
    responses.append(res)
dest = ROOT / "data" / "raw" / "bls_laus_2025.json"
dest.write_text(json.dumps(responses))
print("saved", dest, "-", sum(len(r["Results"]["series"]) for r in responses), "series")
