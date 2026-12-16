# Data sources

Access date for all sources: **3 December 2026**.

## What changed in this refresh (3 December 2026)

- **Trade 2025 completed**: exports 119.02 Mt (+7.5% y/y, a record)
  and imports 6.06 Mt (−11.1% y/y) from GACC via Reuters/Caixin
  (14 Jan 2026). December 2025 alone was 11.3 Mt, a monthly record
  ahead of the export-licensing regime that started 1 Jan 2026.
- **2025 provincial data is year-on-year only**: BigMint published %
  changes (Hebei −4.8%, Jiangsu −3%, Shandong −6%, Liaoning −2.7%,
  Shanxi −12%, Guangdong +1%) and an approximate Hebei figure of
  ~190 Mt. No exact 2025 provincial tonnages were published in
  accessible sources, so `data/provinces_2025_yoy.csv` records only
  the published changes — no tonnage was derived from a % change.
- **2026 year-to-date added** (`data/production_2026_ytd.csv`):
  worldsteel October 2026 release (24 Nov 2026) — China 795.6 Mt
  Jan–Oct (−2.8%), world 1,509.3 Mt (−0.8%), India 144.1 Mt (+5.2%),
  US 72.5 Mt (+6.1%); NBS Jan–Oct pig iron 691.52 Mt and finished
  steel 1,173.48 Mt; GACC Jan–Oct exports 95.5 Mt (−2.3%). These are
  partial-year figures, not a full year — the 2026 full year arrives
  with World Steel in Figures 2027 (~June 2027).
- **NBS vs worldsteel discrepancy, disclosed**: NBS reports 2025 China
  crude steel as 960.1 Mt; worldsteel reports 960.8 Mt (Reuters,
  28 Jan 2026). This repo follows worldsteel for consistency with
  the series and records the NBS figure here.
- The ChinaData API was re-pulled on 3 Dec 2026 and still returns
  2025: China 960.8 Mt, world 1,848.9 Mt — matching the transcription. All figures below were
transcribed by hand from the source named per file; `src/build_clean_data.py`
recomputes every share and growth rate from the transcribed values and
asserts them against the published totals.

## Primary sources

| File | Source | URL |
|---|---|---|
| `../data/world_steel_production.csv` (China and world columns) | World Steel Association (worldsteel), annual crude steel series, via the ChinaData mirror of worldsteel data; world totals from **World Steel in Figures 2026** | https://worldsteel.org/data/world-steel-in-figures/world-steel-in-figures-2026/ and https://chinadata.live/data/steel-production-china-vs-world/ |
| `../data/world_steel_production.csv` (India, Japan, Indonesia columns) | worldsteel, via ChinaData (China) and a worldsteel-based country table, Sep 2026 vintage (India, Japan, Indonesia); world totals from World Steel in Figures 2026 | as above; https://anystat.ai/stats/1255/crude-steel-production-by-country-2015-2025-1785444312 |
| `provinces_2023.csv` | National Bureau of Statistics of China (NBS), reported by SEAISI / Mysteel Global, 24 Jan 2024 | https://www.seaisi.org/details/24152?type=news-rooms |
| `provinces_2024.csv` | NBS data as compiled by BigMint (SteelMint) analysis of CY2024 provincial output; rounded to the nearest Mt | https://www.steelmint.in/chinas-crude-steel-output-drops-to-5-year-low-in-cy24-has-production-plateaued-bigmint-analysis-621721 |
| `provinces_2025_yoy.csv` | BigMint analysis of CY2025 provincial output (via biztrend24): year-on-year changes only, plus approximate Hebei ~190 Mt; no exact tonnages published | BigMint via biztrend24 (2025 provincial % changes) |
| `production_2026_ytd.csv` | worldsteel monthly releases (Oct 2026 release, 24 Nov 2026; Sep 2026 release), NBS Jan–Oct pig iron and finished steel, GACC Jan–Oct exports | https://worldsteel.org/ (monthly crude steel production releases) |
| `process_2025.csv` | World Steel in Figures 2026, "Crude steel production by process 2025" | https://worldsteel.org/data/world-steel-in-figures/world-steel-in-figures-2026/ |
| `apparent_use.csv` | World Steel in Figures 2026, "Apparent steel use 2021 to 2025" (finished steel products) | as above |
| `trade_exports.csv` | General Administration of Customs of China (GACC), finished steel product exports and imports, via Reuters/Caixin reporting of the 2025 annual data (14 Jan 2026) | https://www.seaisi.org/details/24747?type=news-rooms (2021–2023 context); https://www.caixinglobal.com/2026-01-14/chinas-steel-exports-hit-record-high-as-domestic-demand-slumps-102403688.html (2025 exports 119.02 Mt, imports 6.06 Mt, Dec 11.3 Mt monthly record) |
| `top_companies_2025.csv` | World Steel in Figures 2026, "Top 50 steel-producing companies 2025" | as above |
| `decarbonization.csv` | See per-row source column: Nature Communications 2026 (plant-level inventory, 2022); World Steel in Figures 2026 sustainability indicators (2024); CREA China Steel Biannual Review 2024 H2; GMK Center / SEAISI capacity data | https://www.nature.com/articles/s41467-026-76996-1 ; https://energyandcleanair.org/wp/wp-content/uploads/2025/02/CREA_China-Steel-Biannual-Review_2024-H2.pdf |

## Revision note (important)

worldsteel revises earlier years between editions. The China series used
here (2015–2025) is a single worldsteel vintage whose 2024 (1,005.1 Mt)
and 2025 (960.8 Mt) endpoints match World Steel in Figures 2026 exactly;
values for 2016–2023 can differ by up to ~1% from other mirrors of the
same underlying data (e.g. the 2023 China figure is 1,028.9 Mt here vs
1,022.5 Mt in one other worldsteel-based table). Indonesia's figures are
worldsteel estimates (marked `e` in the source). Do not mix these series
with a different edition's values without re-basing.

## What is NOT in the data

- No plant-level output series: worldsteel publishes company tonnages, not
  plant output. The Tangshan figure sometimes quoted (~124 Mt in 2024, about
  60% of Hebei) comes from industry press, not from NBS or worldsteel, and
  is therefore mentioned in the README only as a reported figure, not stored
  as data.
- No exact provincial tonnages for 2025: only year-on-year % changes
  and an approximate Hebei figure (~190 Mt) were published; the 2024
  provincial file covers only the top 7 provinces and is rounded.
- No 2026 full-year figures yet: the year-to-date file covers
  January–October 2026 only. Do not annualise it or compare it with
  full-year totals.
- No official China steel-sector CO2 total is published annually; the
  1,830 Mt figure for 2022 is a peer-reviewed plant-level inventory
  (Nature Communications 2026), not a government statistic.
- Apparent steel use is finished steel products, not crude steel — it is
  not directly comparable with crude production tonnages.
