# Türkiye Air Quality Analysis — PM2.5 Exposure (1998–2024)

A small, reproducible data-analysis project examining **Türkiye's population-weighted
PM2.5 (fine particulate matter) exposure** using the public **Our World in Data (OWID)**
Air Pollution dataset, sourced from the State of Global Air / Health Effects Institute.

Built as a hands-on environmental-data project: load → clean → analyze → visualize,
in Python with **pandas** and **matplotlib**.

![Türkiye PM2.5 exposure trend](turkiye_pm25_trend.png)

## Key findings

- Analyzed the full OWID PM2.5 dataset (**6,912 rows**, **256 entities** incl. countries and regions) and isolated **27 years** of Turkey records (1998–2024).
- Turkey's population-weighted PM2.5 exposure **rose +22.5%** — from **20.9 µg/m³ (1998)** to **25.6 µg/m³ (2024)**.
- Peak exposure was **25.8 µg/m³ in 2015**.
- The 2024 value is **5.1× the WHO Air Quality Guideline** of 5 µg/m³ (annual mean) — Turkey has never been close to compliant in the 1998–2024 record.
- Turkey (25.6 µg/m³, 2024) is **14.4% below** the World average (29.9 µg/m³, 2024) but **126.2% above** the EU-27 average (11.3 µg/m³, 2024).

(Findings regenerate automatically into [`FINDINGS.md`](FINDINGS.md) on every run.)

## How to run

```bash
pip install -r requirements.txt
python analyze_turkiye_air_quality.py
```

The script downloads the latest OWID data, computes the statistics above, writes
`FINDINGS.md` and `turkiye_pm25_processed.csv`, and saves the chart `turkiye_pm25_trend.png`.

## Files

| File | Description |
|------|-------------|
| `analyze_turkiye_air_quality.py` | The analysis script (download, clean, analyze, plot) |
| `turkiye_pm25_trend.png` | PM2.5 exposure trend chart with WHO guideline reference line (1998–2024) |
| `turkiye_pm25_processed.csv` | Cleaned Türkiye PM2.5 time-series extract |
| `FINDINGS.md` | Auto-generated key findings |
| `requirements.txt` | Python dependencies |

## Methodology notes

- **Metric**: population-weighted mean annual exposure to ambient PM2.5 (µg/m³), which
  differs from a simple average of monitoring-station readings by weighting exposure to
  where people actually live.
- **WHO guideline**: the 2021 WHO Air Quality Guideline sets 5 µg/m³ as the annual mean
  PM2.5 threshold associated with minimal health risk.
- **Comparators**: "World" and "European Union (27)" are OWID-provided aggregate entities
  in the same dataset, compared at their latest available year (2024).

## Data source

Our World in Data — Air Pollution (PM2.5 exposure), via the OWID grapher CSV endpoint:
https://ourworldindata.org/grapher/pm25-air-pollution.csv?csvType=full
(Original source: State of Global Air / Health Effects Institute, CC-BY 4.0.)

## Author

**Mustafa Bahadır Özten** — Environmental Engineering, Hacettepe University.
Climate-tech · environmental data · sustainable design.
