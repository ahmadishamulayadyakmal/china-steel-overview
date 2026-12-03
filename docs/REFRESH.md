# Refresh procedure

Data coverage: **full years 2015–2025** (World Steel in Figures 2026)
plus **2026 year-to-date to October 2026** (worldsteel monthly
releases, NBS, GACC). Last full refresh: **3 December 2026**. Next
check: **January 2027**.

## Schedule

- **Monthly check** (first week of the month): run
  `python -m src.refresh_data` from the repo root. It reports whether
  the ChinaData API carries a newer full year. It changes nothing.
- **Full refresh** (only when a newer edition exists): follow the steps
  below. The calendar that matters:
  - **January**: GACC publishes the previous year's annual trade
    (exports/imports) via press reporting; BigMint publishes provincial
    year-on-year changes.
  - **February–March**: NBS annual figures (and the NBS-vs-worldsteel
    gap) are reported.
  - **Monthly**: worldsteel publishes the previous month's production
    (a new release roughly every month, ~3–4 weeks in arrears).
  - **~June**: World Steel in Figures (next: 2027 edition) gives the
    previous full year and revises history.

## Full refresh steps

1. Run the check and note what is new:
   `.venv/bin/python -m src.refresh_data`
2. **New worldsteel monthly release**: extend
   `data/production_2026_ytd.csv` in `src/build_clean_data.py` with
   the new month's rows (China, world, India, US crude steel; NBS pig
   iron and finished steel when reported; GACC exports when reported).
   Never present a partial year as a full year.
3. **New GACC annual trade (January)**: update the trade table in
   `src/build_clean_data.py` (exports, imports, December monthly
   record if any) and the README's trade section.
4. **New BigMint provincial changes (early in the year)**: add the new
   year's % changes to `data/provinces_<YYYY>_yoy.csv`. If exact
   provincial tonnages are published, use them; if only % changes
   are published, store only the % changes — never derive tonnages.
5. **New World Steel in Figures edition (~June)**: the big one.
   - Re-pull `src/download_sources.py` and compare the ChinaData API
     series with the new edition's tables; update the transcribed
     series in `src/build_clean_data.py` (China, world, country
     comparison, process mix, apparent use, top companies).
   - Record any revisions to past years in `data/SOURCES.md` —
     worldsteel revises history between editions (up to ~1%).
   - Move the previous year's YTD file into the full-year series and
     start a new YTD file for the current year.
   - Update the README headline numbers, the notebook, and the app to
     the new year; update `src/validate_data.py` checks and tokens.
   - Update `CURRENT_LAST_FULL_YEAR` and `CURRENT_YTD` in
     `src/refresh_data.py`.
6. **NBS vs worldsteel**: each year, note the gap between the NBS
   China total and the worldsteel total in `data/SOURCES.md` (2025:
   NBS 960.1 Mt vs worldsteel 960.8 Mt). The repo follows worldsteel
   for series consistency.
7. Verify everything before pushing: build script passes, validate
   passes, notebook executes with 0 errors, Streamlit app passes
   AppTest (all four tabs). Then push via the snapshot-push procedure.

## What not to do

- Do not invent a full-year figure for the current year: the only
  full-year source is World Steel in Figures, published ~June of the
  following year.
- Do not annualise partial-year data or compare a YTD figure with a
  full-year total as if they were the same thing.
- Do not mix vintages silently: if a new edition revises a prior year,
  record the revision in `data/SOURCES.md`.
- Do not derive provincial tonnages from year-on-year % changes.
