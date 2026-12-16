# Steel market: China and Indonesia

[![CI](https://github.com/ahmadishamulayadyakmal/steel-market-china-indonesia/actions/workflows/ci.yml/badge.svg)](https://github.com/ahmadishamulayadyakmal/steel-market-china-indonesia/actions/workflows/ci.yml)

**Question:** How much steel do China and Indonesia make and use, where is demand going to 2030, and what does the route (blast furnace or scrap-EAF) mean for carbon?

All chapters read one production table, `data/world_steel_production.csv`. This repo joins three earlier repos with their git history kept.

## Chapters

| Folder | Question | Earlier repo |
|---|---|---|
| `overview/` | How much steel does China make, where, and by which process? 2015-2025 | `china-steel-overview` (this repo's base) |
| `demand/` | Where is apparent steel use going to 2030, by sector? | `steel-demand-forecast` |
| `carbon/` | How much CO2 does the route decide, and how much scrap is there? | `steel-circular-carbon` |

Each folder has its own README, `data/SOURCES.md`, notebook and Streamlit app.

## Data

| Table | What | Source | Licence / terms | Vintage |
|---|---|---|---|---|
| `data/world_steel_production.csv` | Crude steel, China, India, Japan, Indonesia, world, 2015-2025 | worldsteel (World Steel in Figures 2026; ChinaData mirror) | Published statistics, transcribed by hand. Check worldsteel terms before reuse | WSIF 2026; country table Sep 2026; 2025 China and Indonesia are estimates |
| `overview/data/*.csv` | Provinces, process mix, trade, companies, 2026 year to date | NBS, GACC, BigMint, CREA, worldsteel | See `overview/data/SOURCES.md` | Per file in SOURCES.md |
| `demand/data/*.csv` | Apparent use, sector shares, drivers, logistics | worldsteel SRO and WSIF 2026, IISIA/SEAISI, NBS | See `demand/data/SOURCES.md` | China 2018-2020 from SRO Apr 2021 and Apr 2022; later years WSIF 2026 |
| `carbon/data/*.csv` | Route intensity, scrap, recycled share, Indonesia | worldsteel, BIR, IEA/IRENA, Global Energy Monitor | See `carbon/data/SOURCES.md` | Per file in SOURCES.md |

Code is MIT (see `LICENSE`). `data/README.md` explains the difference between production (18.6 Mt for Indonesia in 2024) and apparent consumption (18.3 Mt).

## Results

| Chapter | Result | n |
|---|---|---|
| overview | China crude steel 960.8 Mt in 2025, down 4.4% from 1005.1 Mt in 2024 and 9.8% below the 2020 peak of 1064.8 Mt. China share of world 52.0% | 11 years |
| demand | China apparent use 796.0 Mt in 2025, 16.6% below 2021. In a backtest (train 2018-2022, test 2023-2025) the flat naive forecast has the lowest error (MAPE 9.0%), Holt damped trend 12.9%, log-linear trend 20.5% | China 8 years, Indonesia 4 years |
| demand | Indonesia 2030 apparent use 24.5 Mt (scenario base, 22.5 low, 26.7 high). A scenario, not a fitted forecast | 4 years |
| carbon | BF-BOF 2.34 t CO2 per t steel, scrap-EAF 0.69 t. China runs 10.6% of steel through EAF | 4 routes |

## How to run

```bash
# one chapter, from its folder (overview, demand or carbon)
cd demand
pip install -r requirements.txt
python src/build_data.py && python src/forecast.py && python src/validate_data.py
streamlit run app/app.py
```

`overview` runs `python src/validate_data.py`. `carbon` runs `python src/build_clean_data.py && python src/validate_data.py`. Notebooks are in each `notebooks/` folder. CI (`.github/workflows/ci.yml`) runs these checks for all three chapters.

## Limits

- Indonesia has only 4 years of apparent use, so its forecast is a stated-assumption scenario.
- China demand 2018-2020 and 2021-2025 come from different worldsteel releases.
- Scenario numbers in `carbon/` are calculations from published intensities, not forecasts.
- Data are transcribed from published tables. Nothing here was re-downloaded when this repo was built.
- The notebooks were re-run locally in December 2026. CI runs data builds and validation scripts, not the notebooks.
