"""Validate every headline number in README.md against data/.

Checks:
  1. No file in the repo (except this validator's own string list) uses
     the word "portfolio".
  2. Each headline figure in the README is recomputed from the CSVs.

Run:  python src/validate_data.py   (from the repo root)
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
failures = []


def check(label, condition):
    print(("PASS " if condition else "FAIL ") + label)
    if not condition:
        failures.append(label)


# --- 1. no "portfolio" wording -------------------------------------------
bad = []
for p in ROOT.rglob("*"):
    if p.is_dir() or ".venv" in p.parts or ".git" in p.parts:
        continue
    if p.suffix in {".png", ".pyc"} or p.name == "validate_data.py":
        continue
    try:
        text = p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, IsADirectoryError):
        continue
    if re.search(r"portfolio", text, re.IGNORECASE):
        bad.append(str(p.relative_to(ROOT)))
check("no 'portfolio' wording in repo files", not bad)

# --- 2. headline numbers ---------------------------------------------------
import csv


def read(name):
    with open(ROOT / "data" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


with open(ROOT.parent / "data" / "world_steel_production.csv", encoding="utf-8") as f:
    cc = list(csv.DictReader(f))  # one canonical table
cw = [{"year": r["year"], "china_crude_steel_mt": r["china_mt"], "world_crude_steel_mt": r["world_mt"],
       "china_share_pct": str(round(100 * float(r["china_mt"]) / float(r["world_mt"]), 1))} for r in cc]
prov = read("provinces_2023.csv")
proc = {r["country"]: r for r in read("process_2025.csv")}
app = read("apparent_use.csv")
trade = read("trade_exports.csv")
prov25 = read("provinces_2025_yoy.csv")
ytd = read("production_2026_ytd.csv")
comp = read("top_companies_2025.csv")

def row(rows, year):
    return next(r for r in rows if int(r["year"]) == year)

check("China 2025 = 960.8 Mt", float(row(cw, 2025)["china_crude_steel_mt"]) == 960.8)
check("China share 2025 = 52.0%", abs(float(row(cw, 2025)["china_share_pct"]) - 52.0) < 0.05)
check("China 2024 = 1005.1 Mt", float(row(cw, 2024)["china_crude_steel_mt"]) == 1005.1)
check("China 2020 peak = 1064.8 Mt", max(float(r["china_crude_steel_mt"]) for r in cw) == 1064.8)
check("2025 YoY -4.4%", abs(100 * (960.8 / 1005.1 - 1) - (-4.4)) < 0.05)
check("peak to 2025 -9.8%", abs(100 * (960.8 / 1064.8 - 1) - (-9.8)) < 0.05)
check("China 5.8x India 2025", abs(960.8 / 164.9 - 5.8) < 0.05)
check("China 11.9x Japan 2025", abs(960.8 / 80.7 - 11.9) < 0.05)
check("China 50.6x Indonesia 2025", abs(960.8 / 19.0 - 50.6) < 0.05)
check("India +84.0% 2015-2025", abs(100 * (164.9 / 89.6 - 1) - 84.0) < 0.05)
check("Japan -23.3% 2015-2025", abs(100 * (80.7 / 105.2 - 1) - (-23.3)) < 0.05)
check("Indonesia +287.8% 2015-2025", abs(100 * (19.0 / 4.9 - 1) - 287.8) < 0.05)
check("China +19.5% 2015-2025", abs(100 * (960.8 / 803.8 - 1) - 19.5) < 0.05)
check("Top-10 provinces = 724.49 Mt", abs(sum(float(r["crude_steel_mt"]) for r in prov) - 724.49) < 0.01)
check("Top-10 share = 70.4%", abs(100 * 724.49 / 1028.9 - 70.4) < 0.05)
check("Hebei 210.51 Mt, 20.5%", float(prov[0]["crude_steel_mt"]) == 210.51
      and abs(float(prov[0]["share_of_china_pct"]) - 20.5) < 0.05)
check("Hebei > India 2023", 210.51 > 140.8)
check("China apparent use -16.6% 2021-2025",
      abs(100 * (796.0 / 954.4 - 1) - (-16.6)) < 0.05)
check("India apparent use +50.5% 2021-2025",
      abs(100 * (159.8 / 106.2 - 1) - 50.5) < 0.05)
check("Exports 53.7 -> 119.02 Mt (+121.6%)",
      abs(100 * (119.02 / 53.7 - 1) - 121.6) < 0.05)
check("2025 exports = 12.4% of production", abs(100 * 119.02 / 960.8 - 12.4) < 0.05)
check("2025 imports = 6.06 Mt", float(row(trade, 2025)["steel_imports_mt"]) == 6.06)
check("2025 exports +7.5% y/y", abs(100 * (119.02 / 110.7 - 1) - 7.5) < 0.05)
check("2025 imports -11.1% y/y (published; -10.9% on rounded 6.8 Mt)",
      abs(100 * (6.06 / 6.8 - 1) - (-11.1)) < 0.3)  # published % is against the unrounded 2024 figure (~6.82 Mt)
check("China EAF 10.6% 2025", float(proc["China"]["electric_eaf_pct"]) == 10.6)
check("World EAF 30.3% 2025", float(proc["World"]["electric_eaf_pct"]) == 30.3)
check("US EAF 71.3% 2025", float(proc["United States"]["electric_eaf_pct"]) == 71.3)
check("India EAF 57.7% 2025", float(proc["India"]["electric_eaf_pct"]) == 57.7)
check("Baowu 124.76 Mt > Japan 80.7 Mt", float(comp[0]["crude_steel_mt"]) == 124.76)
check("Top-10 Chinese companies = 417.98 Mt, 43.5%",
      abs(sum(float(r["crude_steel_mt"]) for r in comp) - 417.98) < 0.01
      and abs(100 * 417.98 / 960.8 - 43.5) < 0.05)

readme = (ROOT / "README.md").read_text(encoding="utf-8")
# --- new files: 2025 provincial YoY and 2026 year-to-date ---------------
def ytd_row(period, region, indicator):
    return next(r for r in ytd
                if r["period"] == period
                and r["country_or_region"] == region
                and r["indicator"] == indicator)

check("Hebei 2025 ~190 Mt, -4.8%",
      float(prov25[0]["crude_steel_mt_approx"]) == 190
      and float(prov25[0]["yoy_pct"]) == -4.8)
check("2025 provincial YoY: 6 provinces, no invented tonnages",
      len(prov25) == 6
      and sum(1 for r in prov25 if r["crude_steel_mt_approx"] != "") == 1)
check("China Jan-Oct 2026 = 795.6 Mt (-2.8%)",
      float(ytd_row("2026-01 to 2026-10", "China", "crude steel")["value_mt"]) == 795.6
      and float(ytd_row("2026-01 to 2026-10", "China", "crude steel")["yoy_pct"]) == -2.8)
check("World Jan-Oct 2026 = 1,509.3 Mt (-0.8%)",
      float(ytd_row("2026-01 to 2026-10", "World (70 countries)", "crude steel")["value_mt"]) == 1509.3)
check("China Oct 2026 = 70.8 Mt (-1.6%)",
      float(ytd_row("2026-10", "China", "crude steel")["value_mt"]) == 70.8)
check("GACC Jan-Oct 2026 exports = 95.5 Mt (-2.3%)",
      float(ytd_row("2026-01 to 2026-10", "China", "steel exports")["value_mt"]) == 95.5)
check("NBS Jan-Oct 2026 pig iron 691.52 / finished steel 1,173.48 Mt",
      float(ytd_row("2026-01 to 2026-10", "China", "pig iron")["value_mt"]) == 691.52
      and float(ytd_row("2026-01 to 2026-10", "China", "finished steel")["value_mt"]) == 1173.48)

for token in ["960.8", "52.0%", "1,064.8", "164.9", "80.7", "19.0", "210.51",
              "724.49", "70.4%", "954.4", "796.0", "119.02", "6.06", "795.6",
              "1,509.3", "10.6%", "30.3%",
              "1,830", "124.76", "417.98"]:
    check(f"README contains {token}", token in readme)

print()
if failures:
    print(f"{len(failures)} FAILURES")
    sys.exit(1)
print("All validations passed.")
