"""Download raw state-level ACS 2025 1-year responses to data/raw/ (no transformation; see the notebook).

Needs a Census API key in the CENSUS_API_KEY env var or a .env file at the repo root.
Run from the repo root: python scripts/fetch_acs.py
"""
import os, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
BASE = "https://api.census.gov/data/2025/acs/acs1"

def get_key():
    key = os.environ.get("CENSUS_API_KEY")
    env = ROOT / ".env"
    if not key and env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("CENSUS_API_KEY="):
                key = line.split("=", 1)[1].strip()
    if not key:
        raise SystemExit("Set CENSUS_API_KEY (env var or .env file).")
    return key

# endpoint -> output file, variables requested
CALLS = {
    "":        ("acs_2025_detailed.json", ["B19013_001E", "B01003_001E"]),
    "subject": ("acs_2025_subject.json",  ["S1701_C03_001E", "S1501_C02_015E", "S2701_C05_001E"]),
}
key = get_key()
for ep, (fname, variables) in CALLS.items():
    q = urllib.parse.urlencode({"get": "NAME," + ",".join(variables), "for": "state:*", "key": key})
    url = f"{BASE}/{ep}?{q}" if ep else f"{BASE}?{q}"
    with urllib.request.urlopen(url) as r:
        (RAW / fname).write_bytes(r.read())
    print("saved", RAW / fname)
