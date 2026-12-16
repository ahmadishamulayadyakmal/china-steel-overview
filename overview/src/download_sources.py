"""Download / fetch the open sources behind data/.

Most sources here are web pages or PDFs, not machine-readable APIs, so the
cleaned CSVs were transcribed by hand (see data/SOURCES.md) and this script
records the exact URLs and fetches the one JSON API that exists, so the
China-vs-world series can be re-pulled and compared against the
transcription.

Run:  python src/download_sources.py   (from the repo root)
"""
import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

URLS = {
    "world_steel_in_figures_2026":
        "https://worldsteel.org/data/world-steel-in-figures/world-steel-in-figures-2026/",
    "chinadata_steel_production_api":
        "https://chinadata.live/api/v2/data/steel-production-china-vs-world",
    "seaisi_provinces_2023":
        "https://www.seaisi.org/details/24152?type=news-rooms",
    "crea_china_steel_2024_h2":
        "https://energyandcleanair.org/wp/wp-content/uploads/2025/02/CREA_China-Steel-Biannual-Review_2024-H2.pdf",
}

if __name__ == "__main__":
    for name, url in URLS.items():
        print(f"{name}: {url}")
    req = urllib.request.Request(
        URLS["chinadata_steel_production_api"],
        headers={"User-Agent": "china-steel-overview (research; contact via GitHub)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    rows = payload["data"]["data"]
    out = RAW / "china_world_api.json"
    out.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(f"saved {len(rows)} rows to {out}")
    recent = {r["date"]: r for r in rows if int(r["date"]) >= 2015}
    for year in ("2015", "2020", "2024", "2025"):
        print(year, recent[year])
