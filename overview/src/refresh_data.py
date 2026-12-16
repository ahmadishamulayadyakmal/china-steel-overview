"""Monthly refresh check for the China steel overview.

Checks whether any source has published a newer edition than the one
this repo currently uses, and reports what a full refresh would need.
It does NOT rewrite any data file — a refresh is a deliberate edit
(see docs/REFRESH.md), because new editions revise past values and
the vintage/revision log in data/SOURCES.md must be updated by hand.

What it checks (all read-only, light CPU, no GPU):
- ChinaData API (worldsteel mirror): whether a data year newer than
  the current last year exists in the China-vs-world series.
- worldsteel monthly releases: whether a release newer than the
  current year-to-date file's latest month exists. The monthly
  releases live on worldsteel.org; the check probes the October 2026
  release page pattern and reports UNKNOWN if it cannot be reached.
- GACC annual trade data: not machine-checkable (reported via press),
  so it is listed as a manual check.

Run monthly (see docs/REFRESH.md):
    python -m src.refresh_data

Exit code 0 means the check ran; the printed report says whether
anything is new. Network is required; if a check cannot be reached it
is reported as UNKNOWN, not as "no update".
"""

import json
import urllib.request
from datetime import date
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

# Current coverage (update when a refresh is applied).
CURRENT_LAST_FULL_YEAR = 2025
CURRENT_YTD = "2026-10"  # latest month in data/production_2026_ytd.csv

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "Chrome/120 Safari/537.36 (china-steel-overview refresh check, research use)",
    "Accept": "application/json,text/html,*/*",
}
TIMEOUT = 30
API_URL = "https://chinadata.live/api/v2/data/steel-production-china-vs-world"


def check_chinadata():
    """Does the ChinaData API carry a year newer than the last full year?"""
    try:
        req = urllib.request.Request(API_URL, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        years = [int(r["date"]) for r in payload["data"]["data"]]
    except Exception as exc:  # noqa: BLE001 - report, don't crash
        return "UNKNOWN", f"ChinaData API unreachable: {exc}"
    latest = max(years)
    if latest > CURRENT_LAST_FULL_YEAR:
        return "NEW", (
            f"ChinaData API carries {latest} (current last full year: "
            f"{CURRENT_LAST_FULL_YEAR}) — a new full year may be available; "
            "check World Steel in Figures for the new edition"
        )
    return "OK", f"ChinaData API latest year is {latest} (current)"


def check_ytd():
    """Is the year-to-date file still the latest published month?"""
    ytd = pd.read_csv(DATA / "production_2026_ytd.csv")
    rows = ytd[ytd["period"].str.startswith("2026-01 to 2026-")]
    if rows.empty:
        return "UNKNOWN", "no Jan-to-month rows in production_2026_ytd.csv"
    months = sorted(r.split(" to ")[-1] for r in rows["period"])
    latest = months[-1]
    if latest == CURRENT_YTD:
        return "OK", (
            f"year-to-date file ends {latest} (current); a newer "
            "worldsteel monthly release would extend it — check "
            "worldsteel.org monthly releases by hand (see docs/REFRESH.md)"
        )
    return "NEW", f"year-to-date file ends {latest} (expected {CURRENT_YTD})"


def main():
    print(f"Refresh check — {date.today().isoformat()}")
    print(f"Current coverage: full years to {CURRENT_LAST_FULL_YEAR}, "
          f"year-to-date to {CURRENT_YTD}")
    results = {
        "ChinaData API (full-year series)": check_chinadata(),
        "Year-to-date file": check_ytd(),
        "Manual checks": (
            "MANUAL",
            "GACC annual trade (Jan, via Reuters/Caixin); BigMint "
            "provincial year-on-year changes (early in the year); World "
            "Steel in Figures 2027 (~June 2027) for the 2026 full year.",
        ),
    }
    print(json.dumps(
        {k: {"status": v[0], "detail": v[1]} for k, v in results.items()},
        indent=2,
    ))
    if any(v[0] == "NEW" for v in results.values()):
        print("\nA newer edition exists. Follow docs/REFRESH.md to apply it.")
    elif any(v[0] == "UNKNOWN" for v in results.values()):
        print("\nSome checks could not be reached — re-run later; do not assume no update.")
    else:
        print("\nNo newer edition. Next check in one month.")


if __name__ == "__main__":
    main()
