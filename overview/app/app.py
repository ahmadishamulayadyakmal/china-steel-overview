"""Streamlit dashboard: China Steel Industry Overview.

Run:  streamlit run app/app.py   (from the repo root)
"""
import pathlib

import pandas as pd
import streamlit as st

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


@st.cache_data
def load(name):
    return pd.read_csv(DATA / name)


st.set_page_config(page_title="China Steel Industry Overview", layout="wide")
st.title("China Steel Industry Overview")
st.caption("Crude steel production, provincial concentration, demand, trade "
           "and decarbonisation, 2015–2025, with 2026 year-to-date. Sources: "
           "worldsteel, NBS China, GACC, CREA — see data/SOURCES.md.")

CANON = ROOT.parent / "data" / "world_steel_production.csv"  # one canonical table
cc = pd.read_csv(CANON).drop(columns=["source", "vintage", "note"])
cw = cc.rename(columns={"china_mt": "china_crude_steel_mt", "world_mt": "world_crude_steel_mt"})[["year", "china_crude_steel_mt", "world_crude_steel_mt"]].copy()
cw["china_share_pct"] = (100 * cw["china_crude_steel_mt"] / cw["world_crude_steel_mt"]).round(1)
prov = load("provinces_2023.csv")
proc = load("process_2025.csv")
use = load("apparent_use.csv")
trade = load("trade_exports.csv")
comp = load("top_companies_2025.csv")

latest = cw.iloc[-1]
peak = cw.loc[cw["china_crude_steel_mt"].idxmax()]
c1, c2, c3, c4 = st.columns(4)
c1.metric("China crude steel 2025", f"{latest['china_crude_steel_mt']:.1f} Mt",
          f"{100 * (latest['china_crude_steel_mt'] / cw.iloc[-2]['china_crude_steel_mt'] - 1):.1f}% YoY")
c2.metric("Share of world output", f"{latest['china_share_pct']:.1f}%")
c3.metric("2020 peak", f"{peak['china_crude_steel_mt']:.1f} Mt",
          f"{100 * (latest['china_crude_steel_mt'] / peak['china_crude_steel_mt'] - 1):.1f}% since peak")
c4.metric("Steel exports 2025", "119.02 Mt", "+121.6% vs 2020")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Production", "Provinces", "Process & decarbonisation", "Demand & trade"])

with tab1:
    st.subheader("China vs world crude steel production")
    st.line_chart(cw.set_index("year")[["china_crude_steel_mt", "world_crude_steel_mt"]])
    st.subheader("Country comparison (Mt)")
    st.line_chart(cc.set_index("year")[["china_mt", "india_mt", "japan_mt", "indonesia_mt"]])
    st.dataframe(cc, width="stretch")

with tab2:
    st.subheader("Top 10 steelmaking provinces, 2023 (NBS)")
    st.bar_chart(prov.set_index("province")["crude_steel_mt"])
    st.write("Top-10 provinces produced 724.49 Mt in 2023 — 70.4% of "
             "national output. Hebei alone (210.51 Mt) out-produced India.")
    st.dataframe(prov, width="stretch")
    st.subheader("Top 10 Chinese steel companies, 2025")
    st.bar_chart(comp.set_index("company")["crude_steel_mt"])
    st.dataframe(comp, width="stretch")

with tab3:
    st.subheader("Crude steel by process, 2025 (% of output)")
    st.bar_chart(proc.set_index("country")[["oxygen_bof_pct", "electric_eaf_pct"]])
    st.write("China: 89.4% oxygen (BF-BOF), 10.6% electric (EAF) — vs 30.3% "
             "EAF globally and 71.3% in the US. The 15% EAF target for 2025 "
             "was missed; the next target is 20%+ by 2030.")
    decarb = load("decarbonization.csv")
    st.dataframe(decarb, width="stretch")

with tab4:
    st.subheader("Apparent steel use, finished products (Mt)")
    st.line_chart(use.set_index("year")[["china_mt", "india_mt", "japan_mt", "world_mt"]])
    st.subheader("China steel exports (Mt, GACC)")
    st.bar_chart(trade.set_index("year")["steel_exports_mt"])
    st.write("Exports rose from 53.7 Mt (2020) to a record 119.02 Mt (2025) "
             "as domestic use fell 16.6% from 2021 to 2025. Imports fell to "
             "6.06 Mt in 2025.")
    ytd = load("production_2026_ytd.csv")
    st.subheader("2026 so far — January to October only (not a full year)")
    st.dataframe(ytd, width="stretch")
    st.dataframe(trade, width="stretch")
