# China Steel Industry Overview

How big is China's steel industry, where is it concentrated, and how far
along is its decarbonisation? A business-insight analysis of the world's
largest steel producer, 2015–2025, with 2026 year-to-date figures,
built entirely from open data.

Short answer: China still makes more than half the world's steel, but the
era of growth is over. Output peaked in 2020 and has fallen in four of the
five years since; domestic demand has fallen faster, so the surplus is
being exported at record volumes; and the green transition is lagging —
electric arc furnaces make up only about a tenth of output, far below the
world average and the government's own 2025 target.

All numbers below come from the World Steel Association (worldsteel), the
National Bureau of Statistics of China (NBS), the General Administration
of Customs (GACC), CREA, and a peer-reviewed plant-level emissions
inventory. Full citations per file are in [`data/SOURCES.md`](data/SOURCES.md).
Nothing in this repository is modelled or estimated by the author except
the derived shares and growth rates documented in
[`src/build_clean_data.py`](src/build_clean_data.py).

## Key findings

### 1. More than half the world's steel — but past the peak

- China produced **960.8 Mt of crude steel in 2025, 52.0% of world
  output (1,848.9 Mt)** (World Steel in Figures 2026; the 2025 China
  figure is a worldsteel estimate).
- That is **down 4.4% on 2024 (1,005.1 Mt)** and **9.8% below the 2020
  peak of 1,064.8 Mt**. World output is also down, from its 2021 peak
  of 1,963 Mt to 1,849 Mt in 2025 — but China has fallen further from
  its peak than the rest of the world has.
- China alone makes **5.8x India's output (164.9 Mt), 11.9x Japan's
  (80.7 Mt), and 50.6x Indonesia's (19.0 Mt)** in 2025.

### 2. The growth story has moved to India and Indonesia

- **India: 89.6 Mt (2015) → 164.9 Mt (2025), +84.0%**, and now the
  world's second-largest producer, having overtaken Japan.
- **Japan: 105.2 Mt → 80.7 Mt, −23.3%** over the same decade.
- **Indonesia: 4.9 Mt → 19.0 Mt, +287.8%** — the fastest growth of
  the four, albeit from a small base (worldsteel estimates).
- China grew only **+19.5%** over 2015–2025, and all of that growth
  happened before 2020.

### 3. Production is concentrated in a handful of provinces

- In 2023 the **top 10 steelmaking provinces produced 724.49 Mt,
  70.4% of national output** (NBS via SEAISI/Mysteel).
- **Hebei alone produced 210.51 Mt in 2023 — 20.5% of China, and more
  than India's entire national output that year (140.8 Mt).**
  Jiangsu was second at 118.59 Mt, followed by Shandong (74.56 Mt),
  Liaoning (73.44 Mt) and Shanxi (62.92 Mt).
- Industry press reports Tangshan city at roughly 124 Mt in 2024 —
  about 60% of Hebei and more than Japan's whole 2024 output — but
  that figure is not from NBS or worldsteel, so it is not stored as
  data here (see `data/SOURCES.md`).
- For **2025 only year-on-year changes were published** (BigMint):
  Hebei ~190 Mt (−4.8%), Jiangsu −3%, Shandong −6%, Liaoning −2.7%,
  Shanxi −12%, Guangdong +1%. No exact 2025 provincial tonnages were
  published in accessible sources, so none are stored here — see
  `data/provinces_2025_yoy.csv`, which records only the published
  changes and the one approximate figure.

### 4. Domestic demand is falling faster than output — so steel is exported

- Apparent steel use (finished products) in China fell from **954.4 Mt
  in 2021 to 796.0 Mt in 2025, −16.6%**, while India's rose **+50.5%**
  (106.2 → 159.8 Mt) and world use fell only −6.7%.
- Steel exports filled the gap: **53.7 Mt in 2020 → 119.02 Mt in 2025,
  +121.6%**, a record that finally passed the 2015 peak of 112.4 Mt.
  Exports were **12.4% of 2025 production**. Imports fell to **6.06 Mt
  in 2025 (−11.1%; 6.8 Mt in 2024)**. December 2025 alone set a monthly
  record at 11.3 Mt, as exporters front-loaded shipments ahead of the
  export-licensing regime that started on 1 January 2026 (GACC).

### 5. Decarbonisation is the weak spot

- **Electric arc furnaces (EAF) are only 10.6% of China's crude steel
  in 2025, vs 30.3% globally, 57.7% in India and 71.3% in the US**
  (World Steel in Figures 2026). The 2024 figure was 10.2%.
- That misses the government's target of **15% EAF by 2025**; the
  next target is **20%+ by 2030**. CREA estimates that reaching 15%
  would cut CO2 by **more than 160 Mt a year**, and that meeting the
  2025 target required cutting blast-furnace output by **over 90 Mt**.
- China's steel industry emitted **1,830 Mt of CO2 in 2022, 54% of
  global steel-related CO2 (3.6 Gt)**, according to a peer-reviewed
  plant-level inventory (Nature Communications 2026). The world
  average CO2 intensity was **1.92 t CO2 per tonne of crude steel in
  2024** (worldsteel sustainability indicators).
- Overcapacity persists: crude steel capacity was **1,173 Mt/yr in
  2023 at 86.9% utilisation** (GMK Center/SEAISI), and global steel
  overcapacity was estimated at **~560 Mt in 2024** (CREA/OECD).

### 6. 2026 so far — partial year, not a full year

January–October 2026 (worldsteel October release, 24 November 2026;
NBS for pig iron and finished steel; GACC for exports):

- **China: 795.6 Mt of crude steel in Jan–Oct 2026, −2.8% year on
  year** (October alone: 70.8 Mt, −1.6%). The decline continues, but
  more slowly than 2025's −4.4%.
- **World (70 countries): 1,509.3 Mt, −0.8%.** India kept growing
  (144.1 Mt, +5.2%) and the US rebounded (72.5 Mt, +6.1%).
- NBS reports China Jan–Oct pig iron at **691.52 Mt** and finished
  steel at **1,173.48 Mt**.
- Steel exports were **95.5 Mt in Jan–Oct 2026, −2.3% year on year** —
  the export surge is easing as licensing bites.

These are ten months, not a year: do not compare them with full-year
totals. The 2026 full year arrives with World Steel in Figures 2027
(~June 2027). See `data/production_2026_ytd.csv`.

### 7. One company is bigger than most countries

- **China Baowu produced 124.76 Mt in 2025 — more than Japan's
  entire national output (80.7 Mt).** The top 10 Chinese companies
  produced 417.98 Mt, 43.5% of national output (World Steel in
  Figures 2026).

## How to run

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python src/build_clean_data.py   # rebuilds data/ from the transcribed tables
.venv/bin/streamlit run app/app.py         # dashboard
```

The notebook `notebooks/01_eda_china_steel.ipynb` reproduces every chart
in this README from `data/`.

## Data

| File | Content | Years |
|---|---|---|
| `data/china_world_production.csv` | China vs world crude steel, share | 2015–2025 |
| `data/country_comparison.csv` | China, India, Japan, Indonesia, world | 2015–2025 |
| `data/provinces_2023.csv` | Top 10 provinces (NBS) | 2023 |
| `data/provinces_2024.csv` | Top 7 provinces, rounded (BigMint) | 2024 |
| `data/provinces_2025_yoy.csv` | Provincial year-on-year changes only (BigMint); Hebei ~190 Mt | 2025 |
| `data/production_2026_ytd.csv` | Jan–Oct 2026, partial year (worldsteel, NBS, GACC) | 2026 YTD |
| `data/process_2025.csv` | BOF vs EAF share by country | 2025 |
| `data/apparent_use.csv` | Apparent steel use, finished products | 2021–2025 |
| `data/trade_exports.csv` | Steel exports (GACC) | 2020–2025 |
| `data/top_companies_2025.csv` | Top 10 Chinese steel companies | 2025 |
| `data/decarbonization.csv` | Emissions, intensity, capacity, targets | various |

## Limitations — read before reusing these numbers

- **worldsteel revises history.** Earlier years are revised between
  editions; figures for 2016–2023 can differ by up to ~1% from other
  mirrors of the same data. This repo uses one consistent vintage and
  cross-checks its 2024/2025 endpoints against World Steel in Figures
  2026 (see `data/SOURCES.md`).
- **2025 China production is a worldsteel estimate** (`e` in the
  source); Indonesia's figures are estimates throughout.
- **NBS and worldsteel differ slightly on 2025 China output**: NBS
  reports 960.1 Mt, worldsteel 960.8 Mt (a 0.7 Mt gap). This repo
  follows worldsteel for consistency with the series and notes the
  NBS figure in `data/SOURCES.md`.
- **2026 figures are January–October only** — partial-year data, not
  a full-year total, and not comparable with the 2015–2025 series
  without annualising (which this repo does not do).
- **Apparent steel use is finished products, not crude steel** — do
  not subtract it from crude production to derive a balance.
- **No official annual China steel-sector CO2 total exists.** The
  1,830 Mt figure is a peer-reviewed inventory for 2022, not a
  government statistic, and the 1.92 t CO2/t intensity comes from
  worldsteel's reporting-company sample (51% of world production),
  not from all Chinese mills.
- Provincial data covers the top 10 (2023) / top 7 (2024) provinces
  only, and the 2024 provincial values are rounded to the nearest Mt.
  For 2025 only year-on-year changes were published — no exact
  provincial tonnages exist in accessible sources, so none are stored.
- This is a descriptive overview, not a causal analysis: the demand
  slump, the export surge and the slow EAF transition overlap, and
  this repo does not attribute shares of the change to individual
  causes.
