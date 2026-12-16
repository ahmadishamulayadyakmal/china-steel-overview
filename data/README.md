# Shared data

## `world_steel_production.csv` (canonical)

Crude steel production, Mt, 2015-2025, for China, India, Japan, Indonesia and the world.
All three chapters (`overview/`, `demand/`, `carbon/`) read this one table. There is no
other copy of these numbers in the repo.

| Column | Meaning |
|---|---|
| `year` | Calendar year |
| `china_mt`, `india_mt`, `japan_mt`, `indonesia_mt`, `world_mt` | Crude steel production, Mt |
| `source` | Where the numbers come from |
| `vintage` | Which release the numbers belong to |
| `note` | Caveats (2025 China and Indonesia are worldsteel estimates) |

Sources: World Steel Association (worldsteel), World Steel in Figures 2026 (world totals,
China 2024-2025), ChinaData mirror of worldsteel (China series), and a worldsteel-based
country table of Sep 2026 (India, Japan, Indonesia). Full citations: `overview/data/SOURCES.md`.

`china_share_pct` is not stored. The overview chapter computes it as `china_mt / world_mt`.

## Production is not consumption

- **Production** (this table): Indonesia 2024 = 18.6 Mt (worldsteel).
- **Apparent consumption** (`demand/data/steel_demand.csv`, column `demand_mt`): Indonesia
  2024 = 18.3 Mt (SEAISI / IISIA). It is a different quantity (production plus imports
  minus exports), so the two numbers are not expected to match.
- Another repo, `indonesia-nickel-downstream`, lists 17.0 Mt for 2024 from a USGS table.
  That value is not used here.

## Vintages in `demand/data/steel_demand.csv`

China apparent use 2018-2020 comes from worldsteel Short Range Outlook releases of April
2021 and April 2022 (via the Nippon Steel factbook). 2021-2025 come from World Steel in
Figures 2026. The `vintage_note` column marks each row. The series mixes releases, so the
2020 value (1006.3 Mt) may have been revised since.
