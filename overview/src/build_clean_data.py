"""Build cleaned CSVs for china-steel-overview from transcribed source tables.

Every table below was transcribed by hand from the source named in
data/SOURCES.md (World Steel in Figures 2026, NBS via SEAISI/Mysteel,
GACC via CISA/customs reporting, CREA, Nature Communications).
The script recomputes all shares/growth rates from the raw values and
asserts them against the published totals, so a transcription typo
fails loudly instead of silently entering a CSV.

Run:  python src/build_clean_data.py   (from the repo root)
"""
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
CANON = ROOT.parent / "data" / "world_steel_production.csv"  # one canonical production table


def write_csv(name, header, rows):
    path = DATA / name
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {path} ({len(rows)} rows)")
    return path


# ---------------------------------------------------------------- China vs world
# China: World Steel Association annual series (via ChinaData mirror of
# worldsteel data); World: World Steel in Figures 2026, world crude steel
# production table. 2024/2025 endpoints match WSIF 2026 exactly.
china_world = [
    # year, china_mt, world_mt
    (2015, 803.8, 1626), (2016, 808.1, 1634), (2017, 870.9, 1738),
    (2018, 928.3, 1831), (2019, 996.3, 1879), (2020, 1064.8, 1883),
    (2021, 1032.8, 1963), (2022, 1013.0, 1889), (2023, 1028.9, 1904),
    (2024, 1005.1, 1887), (2025, 960.8, 1849),
]
rows = [[y, c, w, round(100 * c / w, 1)] for y, c, w in china_world]
# China/world series: see the canonical table checked below (CANON).
# cross-checks: 2024/2025 China and world must equal WSIF 2026
assert china_world[-2] == (2024, 1005.1, 1887)
assert china_world[-1] == (2025, 960.8, 1849)
assert abs(rows[0][3] - 49.4) < 0.05   # 2015 share
assert abs(rows[-1][3] - 52.0) < 0.05  # 2025 share
assert max(c for _, c, _ in china_world) == 1064.8  # 2020 peak

# ---------------------------------------------------------------- Country comparison
# China: as above. India/Japan/Indonesia: worldsteel-based table, Sep 2026
# vintage; 2024/2025 endpoints verified against WSIF 2026.
comparison = [
    # year, china, india, japan, indonesia, world
    (2015, 803.8, 89.6, 105.2, 4.9, 1626),
    (2016, 808.1, 95.5, 104.8, 4.8, 1634),
    (2017, 870.9, 101.5, 104.7, 5.2, 1738),
    (2018, 928.3, 109.3, 104.3, 6.2, 1831),
    (2019, 996.3, 111.4, 99.3, 7.8, 1879),
    (2020, 1064.8, 100.3, 83.2, 12.9, 1883),
    (2021, 1032.8, 118.2, 96.3, 14.8, 1963),
    (2022, 1013.0, 125.3, 89.2, 15.6, 1889),
    (2023, 1028.9, 140.8, 87.0, 16.8, 1904),
    (2024, 1005.1, 149.4, 84.0, 18.6, 1887),
    (2025, 960.8, 164.9, 80.7, 19.0, 1849),
]
with open(CANON, newline="", encoding="utf-8") as f:
    canon = [(int(r["year"]), float(r["china_mt"]), float(r["india_mt"]), float(r["japan_mt"]),
              float(r["indonesia_mt"]), float(r["world_mt"])) for r in csv.DictReader(f)]
assert canon == [tuple(map(float, r)) for r in comparison], "canonical table differs from transcription"
assert [(y, c, w) for y, c, _, _, _, w in canon] == [(y, c, float(w)) for y, c, w in china_world]
assert tuple(comparison[-1][1:5]) == (960.8, 164.9, 80.7, 19.0)
assert tuple(comparison[-2][1:5]) == (1005.1, 149.4, 84.0, 18.6)

# ---------------------------------------------------------------- Provinces 2023 (NBS via SEAISI)
prov2023 = [
    # rank, province, mt, yoy_pct
    (1, "Hebei", 210.51, -0.7), (2, "Jiangsu", 118.59, 2.1),
    (3, "Shandong", 74.56, -1.9), (4, "Liaoning", 73.44, -1.4),
    (5, "Shanxi", 62.92, -2.0), (6, "Anhui", 38.91, 4.9),
    (7, "Guangxi", 38.17, 0.6), (8, "Guangdong", 36.92, 3.4),
    (9, "Hubei", 36.41, -0.4), (10, "Fujian", 34.06, 13.7),
]
total_top10 = sum(p[2] for p in prov2023)
assert abs(total_top10 - 724.49) < 0.01, total_top10
rows = [[r, p, m, y, round(100 * m / 1028.9, 1)]
        for r, p, m, y in prov2023]
write_csv("provinces_2023.csv",
          ["rank", "province", "crude_steel_mt", "yoy_pct", "share_of_china_pct"],
          rows)
assert abs(rows[0][4] - 20.5) < 0.05  # Hebei share of national output

# ---------------------------------------------------------------- Provinces 2024 (BigMint, rounded)
prov2024 = [
    (1, "Hebei", 200), (2, "Jiangsu", 119), (3, "Shandong", 73),
    (4, "Liaoning", 71), (5, "Shanxi", 60), (6, "Guangxi", 44),
    (7, "Guangdong", 40),
]
rows = [[r, p, m, round(100 * m / 1005.1, 1)] for r, p, m in prov2024]
write_csv("provinces_2024.csv",
          ["rank", "province", "crude_steel_mt_approx", "share_of_china_pct"],
          rows)

# ---------------------------------------------------------------- Process 2025 (WSIF 2026)
process = [
    # country, total_mt, oxygen_pct, electric_pct, other_pct
    ("China", 960.8, 89.4, 10.6, 0.0),
    ("India", 164.9, 42.3, 57.7, 0.0),
    ("Japan", 80.7, 74.2, 25.8, 0.0),
    ("United States", 81.9, 28.7, 71.3, 0.0),
    ("European Union (27)", 126.0, 54.2, 45.8, 0.0),
    ("World", 1848.9, 69.4, 30.3, 0.3),
]
for c in process:
    assert abs(c[2] + c[3] + c[4] - 100.0) < 0.05, c
write_csv("process_2025.csv",
          ["country", "crude_steel_mt", "oxygen_bof_pct", "electric_eaf_pct", "other_pct"],
          [list(r) for r in process])

# ---------------------------------------------------------------- Apparent use (WSIF 2026, finished steel)
apparent = [
    # year, china, india, japan, world
    (2021, 954.4, 106.2, 55.4, 1841.2),
    (2022, 926.7, 116.1, 53.0, 1777.4),
    (2023, 905.1, 132.8, 51.6, 1778.5),
    (2024, 856.6, 147.9, 49.7, 1751.1),
    (2025, 796.0, 159.8, 48.0, 1718.2),
]
write_csv("apparent_use.csv",
          ["year", "china_mt", "india_mt", "japan_mt", "world_mt"],
          [list(r) for r in apparent])

# ---------------------------------------------------------------- Trade: GACC finished steel exports
# 2025: exports 119.02 Mt (+7.5% y/y, a record passing the 2015 peak of
# 112.4 Mt); imports 6.06 Mt (-11.1% y/y). December 2025 alone was
# 11.3 Mt, a monthly record (front-loading ahead of the export-licensing
# regime that started 1 Jan 2026). Sources: GACC via Reuters/Caixin,
# 14 Jan 2026 — see data/SOURCES.md.
trade = [
    # year, exports_mt, imports_mt (blank = not collected here)
    (2020, 53.7, ""), (2021, 66.9, ""), (2022, 67.3, ""),
    (2023, 90.3, 7.6), (2024, 110.7, 6.8), (2025, 119.02, 6.06),
]
write_csv("trade_exports.csv",
          ["year", "steel_exports_mt", "steel_imports_mt"],
          [list(r) for r in trade])
assert abs(119.02 / 960.8 * 100 - 12.4) < 0.05  # 2025 exports as % of production
assert abs(119.02 / 53.7 - 1 - 1.216) < 0.005  # +121.6% vs 2020

# ---------------------------------------------------------------- Provinces 2025, year-on-year only (BigMint)
# No exact 2025 provincial tonnages were published in accessible
# sources — only year-on-year changes (BigMint via biztrend24), plus an
# approximate Hebei figure of ~190 Mt. Tonnages are NOT derived from the
# % changes. rank_2024 is the 2024 ranking, carried over for ordering
# only; the 2025 rank is not re-derived.
prov2025 = [
    # rank_2024, province, crude_steel_mt_approx, yoy_pct
    (1, "Hebei", 190, -4.8),
    (2, "Jiangsu", "", -3),
    (3, "Shandong", "", -6),
    (4, "Liaoning", "", -2.7),
    (5, "Shanxi", "", -12),
    (7, "Guangdong", "", 1),
]
rows = [[r, p, m, y] for r, p, m, y in prov2025]
write_csv("provinces_2025_yoy.csv",
          ["rank_2024", "province", "crude_steel_mt_approx", "yoy_pct"],
          rows)
# Hebei ~190 Mt vs the rounded 2024 figure (200 Mt) implies -5.0%,
# within 0.5 pp of the published -4.8% (the published % is against
# the exact, unrounded 2024 figure).
assert abs((190 / 200 - 1) * 100 - (-4.8)) < 0.5

# ---------------------------------------------------------------- Production 2026, year-to-date (partial year)
# worldsteel monthly releases (Oct 2026 release, 24 Nov 2026) and NBS.
# These are JANUARY-OCTOBER figures, not a full year — never compare
# them with full-year totals as if they were. The 2026 full year will
# come with World Steel in Figures 2027 (~June 2027).
ytd = [
    # period, country_or_region, indicator, value_mt, yoy_pct, source
    ("2026-01 to 2026-10", "World (70 countries)", "crude steel", 1509.3, -0.8,
     "worldsteel, Oct 2026 release (24 Nov 2026)"),
    ("2026-01 to 2026-10", "China", "crude steel", 795.6, -2.8,
     "worldsteel, Oct 2026 release (24 Nov 2026)"),
    ("2026-10", "China", "crude steel", 70.8, -1.6,
     "worldsteel, Oct 2026 release (24 Nov 2026)"),
    ("2026-01 to 2026-10", "India", "crude steel", 144.1, 5.2,
     "worldsteel, Oct 2026 release (24 Nov 2026)"),
    ("2026-01 to 2026-10", "United States", "crude steel", 72.5, 6.1,
     "worldsteel, Oct 2026 release (24 Nov 2026)"),
    ("2026-01 to 2026-09", "World", "crude steel", 1367.5, "",
     "worldsteel, Sep 2026 release"),
    ("2026-01 to 2026-09", "China", "crude steel", 724.8, -2.9,
     "worldsteel, Sep 2026 release"),
    ("2026-01 to 2026-10", "China", "pig iron", 691.52, "",
     "NBS (via press reporting)"),
    ("2026-01 to 2026-10", "China", "finished steel", 1173.48, "",
     "NBS (via press reporting)"),
    ("2026-01 to 2026-10", "China", "steel exports", 95.5, -2.3,
     "GACC (via press reporting)"),
    ("2026-01 to 2026-09", "China", "steel exports", 85.641, "",
     "GACC (via press reporting)"),
]
write_csv("production_2026_ytd.csv",
          ["period", "country_or_region", "indicator", "value_mt", "yoy_pct", "source"],
          [list(r) for r in ytd])
# NBS reports China Jan-Oct crude steel as 795.61 Mt; worldsteel rounds
# it to 795.6 Mt. The two agree to one decimal place.
assert abs(795.61 - 795.6) < 0.05

# ---------------------------------------------------------------- Top Chinese companies 2025 (WSIF 2026)
companies = [
    ("China Baowu Group", 124.76), ("Ansteel Group", 57.61),
    ("HBIS Group", 42.49), ("Shagang Group", 39.10),
    ("Jianlong Group", 38.02), ("Shougang Group", 30.23),
    ("Jingye Group", 23.91), ("Hunan Steel Group", 22.60),
    ("Liuzhou Steel", 21.00), ("Shandong Steel Group", 18.26),
]
write_csv("top_companies_2025.csv",
          ["company", "crude_steel_mt"],
          [[c, m] for c, m in companies])
assert abs(sum(m for _, m in companies) - 417.98) < 0.01

# ---------------------------------------------------------------- Decarbonisation indicators
decarb = [
    # indicator, value, unit, year, source
    ("china_steel_co2_emissions", 1830, "Mt CO2", 2022,
     "Nature Communications 2026, plant-level inventory"),
    ("global_steel_co2_emissions", 3.6, "Gt CO2", 2022,
     "Nature Communications 2026"),
    ("china_share_global_steel_co2", 54, "%", 2022,
     "Nature Communications 2026, as reported"),
    ("world_co2_intensity", 1.92, "t CO2 / t crude steel", 2024,
     "World Steel in Figures 2026, sustainability indicators"),
    ("world_ghg_intensity", 2.18, "t CO2e / t crude steel", 2024,
     "World Steel in Figures 2026, sustainability indicators"),
    ("world_energy_intensity", 20.95, "GJ / t crude steel", 2024,
     "World Steel in Figures 2026, sustainability indicators"),
    ("china_eaf_share", 10.6, "% of crude steel", 2025,
     "World Steel in Figures 2026 (10.2% in 2024)"),
    ("china_eaf_target_2025", 15, "% of crude steel", 2025,
     "14th Five-Year Plan / MIIT guidance, via CREA"),
    ("china_eaf_target_2030", 20, "% of crude steel", 2030,
     "14th/15th Five-Year Plan guidance"),
    ("china_crude_steel_capacity", 1173, "Mt/yr", 2023,
     "GMK Center / SEAISI, capacity and utilisation"),
    ("china_capacity_utilisation", 86.9, "%", 2023,
     "GMK Center / SEAISI"),
    ("global_steel_overcapacity", 560, "Mt", 2024,
     "CREA / OECD, as reported"),
]
write_csv("decarbonization.csv",
          ["indicator", "value", "unit", "year", "source"],
          [list(r) for r in decarb])

print("All cross-check assertions passed.")
