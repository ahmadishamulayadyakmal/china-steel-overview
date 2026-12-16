"""Generate notebooks/01_eda_china_steel.ipynb from data/.

Run:  python notebooks/build_notebook.py   (from the repo root)
Then execute it with:  .venv/bin/python -m jupyter nbconvert --to notebook
--execute notebooks/01_eda_china_steel.ipynb --output 01_eda_china_steel.ipynb --allow-errors
(the --allow-errors flag is only for inspection; the executed notebook
must contain zero error outputs before pushing — see src/validate_data.py
and the manual verification step in the README workflow).
"""
import pathlib

import nbformat as nbf

ROOT = pathlib.Path(__file__).resolve().parent.parent
NB = ROOT / "notebooks" / "01_eda_china_steel.ipynb"

nb = nbf.v4.new_notebook()
nb.metadata.kernelspec = {"display_name": "Python 3",
                          "language": "python", "name": "python3"}

cells = []

cells.append(nbf.v4.new_markdown_cell(
    "# China Steel Industry Overview — EDA\n\n"
    "Business question: how big is China's steel industry, where is it\n"
    "concentrated, and how far along is its decarbonisation?\n\n"
    "All data comes from `data/` (World Steel Association, NBS China, GACC,\n"
    "CREA, Nature Communications — see `data/SOURCES.md`). Nothing here is\n"
    "modelled; every chart is drawn from the cleaned CSVs."))

cells.append(nbf.v4.new_code_cell(
    "import pathlib\n"
    "import matplotlib.pyplot as plt\n"
    "import pandas as pd\n\n"
    "DATA = pathlib.Path('../data')\n"
    "plt.rcParams['figure.figsize'] = (10, 5)\n"
    "plt.rcParams['axes.grid'] = True\n\n"
    "cc = pd.read_csv(pathlib.Path('../../data/world_steel_production.csv')).drop(columns=['source', 'vintage', 'note'])\n"
    "cw = cc.rename(columns={'china_mt': 'china_crude_steel_mt', 'world_mt': 'world_crude_steel_mt'})[['year', 'china_crude_steel_mt', 'world_crude_steel_mt']].copy()\n"
    "cw['china_share_pct'] = (100 * cw['china_crude_steel_mt'] / cw['world_crude_steel_mt']).round(1)\n"
    "prov = pd.read_csv(DATA / 'provinces_2023.csv')\n"
    "proc = pd.read_csv(DATA / 'process_2025.csv')\n"
    "use = pd.read_csv(DATA / 'apparent_use.csv')\n"
    "trade = pd.read_csv(DATA / 'trade_exports.csv')\n"
    "comp = pd.read_csv(DATA / 'top_companies_2025.csv')\n"
    "cw.head()"))

cells.append(nbf.v4.new_markdown_cell(
    "## 1. China vs the world: past the peak\n\n"
    "China's output peaked in 2020 at 1,064.8 Mt. Its share of world output\n"
    "peaked the same year and has drifted down since."))

cells.append(nbf.v4.new_code_cell(
    "fig, ax1 = plt.subplots()\n"
    "ax1.plot(cw['year'], cw['china_crude_steel_mt'], marker='o', label='China')\n"
    "ax1.plot(cw['year'], cw['world_crude_steel_mt'], marker='s', label='World')\n"
    "ax1.set_ylabel('Crude steel (Mt)')\n"
    "ax1.set_title('Crude steel production: China vs world, 2015-2025')\n"
    "ax1.legend(loc='upper left')\n"
    "ax2 = ax1.twinx()\n"
    "ax2.plot(cw['year'], cw['china_share_pct'], marker='^', color='tab:red',\n"
    "         label=\"China share\")\n"
    "ax2.set_ylabel(\"China share of world (%)\")\n"
    "ax2.set_ylim(40, 60)\n"
    "fig.tight_layout()\n"
    "plt.show()\n"
    "print(cw.assign(yoy_pct=cw['china_crude_steel_mt'].pct_change().mul(100).round(1)).to_string(index=False))"))

cells.append(nbf.v4.new_markdown_cell(
    "## 2. The growth story moved to India and Indonesia\n\n"
    "Indexed to 2015 = 100, the divergence is stark: Indonesia nearly\n"
    "quadrupled, India rose 84%, China is up only 19.5% (all of it before\n"
    "2020), and Japan fell 23%."))

cells.append(nbf.v4.new_code_cell(
    "idx = cc.set_index('year')[['china_mt', 'india_mt', 'japan_mt', 'indonesia_mt']]\n"
    "idx = idx.div(idx.iloc[0]).mul(100)\n"
    "idx.plot(marker='o')\n"
    "plt.ylabel('Crude steel production (2015 = 100)')\n"
    "plt.title('Diverging trajectories, indexed 2015 = 100')\n"
    "plt.show()\n"
    "print(idx.round(1).to_string())\n"
    "print('\\n2025 multiples of India:', round(960.8 / 164.9, 1),\n"
    "      '| of Japan:', round(960.8 / 80.7, 1),\n"
    "      '| of Indonesia:', round(960.8 / 19.0, 1))"))

cells.append(nbf.v4.new_markdown_cell(
    "## 3. Provincial concentration (2023, NBS)\n\n"
    "The top 10 provinces make 70.4% of national output. Hebei alone\n"
    "(210.5 Mt) out-produces India."))

cells.append(nbf.v4.new_code_cell(
    "prov.sort_values('crude_steel_mt').plot.barh(x='province', y='crude_steel_mt', legend=False)\n"
    "plt.xlabel('Crude steel 2023 (Mt)')\n"
    "plt.title('Top 10 steelmaking provinces, 2023 (NBS)')\n"
    "plt.tight_layout()\n"
    "plt.show()\n"
    "print(prov.to_string(index=False))"))

cells.append(nbf.v4.new_markdown_cell(
    "## 4. Process mix: China's EAF gap (2025)\n\n"
    "China is 89.4% oxygen (BF-BOF) and 10.6% electric (EAF); the world is\n"
    "69.4% / 30.3%. India and the US are majority-EAF."))

cells.append(nbf.v4.new_code_cell(
    "p = proc.set_index('country')[['oxygen_bof_pct', 'electric_eaf_pct']]\n"
    "p.plot.barh(stacked=True)\n"
    "plt.xlabel('Share of crude steel (%)')\n"
    "plt.title('Crude steel production by process, 2025')\n"
    "plt.tight_layout()\n"
    "plt.show()\n"
    "print(proc.to_string(index=False))"))

cells.append(nbf.v4.new_markdown_cell(
    "## 5. Demand: China down, India up\n\n"
    "Apparent steel use (finished products) fell 16.6% in China from 2021\n"
    "to 2025 while rising 50.5% in India."))

cells.append(nbf.v4.new_code_cell(
    "use.set_index('year').plot(marker='o')\n"
    "plt.ylabel('Apparent steel use, finished products (Mt)')\n"
    "plt.title('Apparent steel use, 2021-2025')\n"
    "plt.show()\n"
    "print(use.assign(china_yoy=use['china_mt'].pct_change().mul(100).round(1)).to_string(index=False))"))

cells.append(nbf.v4.new_markdown_cell(
    "## 6. Exports absorbed the surplus\n\n"
    "Finished steel exports more than doubled from 53.7 Mt (2020) to a\n"
    "record 119.02 Mt (2025) — 12.4% of that year's production. Imports "
    "fell to 6.06 Mt in 2025."))

cells.append(nbf.v4.new_code_cell(
    "trade.plot.bar(x='year', y='steel_exports_mt', legend=False)\n"
    "plt.ylabel('Steel exports (Mt)')\n"
    "plt.title('China steel exports (GACC), 2020-2025')\n"
    "plt.tight_layout()\n"
    "plt.show()\n"
    "print(trade.assign(exports_growth_pct=trade['steel_exports_mt'].pct_change().mul(100).round(1)).to_string(index=False))\n"
    "print('Top 10 Chinese companies 2025 (Mt):', comp['crude_steel_mt'].sum(),\n"
    "      '= %.1f%% of national output' % (100 * comp['crude_steel_mt'].sum() / 960.8))"))

nb["cells"] = cells
nbf.write(nb, NB)
print(f"wrote {NB} ({len(cells)} cells)")
