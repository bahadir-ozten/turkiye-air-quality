# -*- coding: utf-8 -*-
"""
Turkiye Air Quality (PM2.5) Analysis
Real, reproducible analysis of Turkey's population-weighted PM2.5 exposure
using the Our World in Data (OWID) Air Pollution dataset (sourced from the
State of Global Air / Health Effects Institute).

Author: Mustafa Bahadir Ozten
Run:  python analyze_turkiye_air_quality.py
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OWID_URL = "https://ourworldindata.org/grapher/pm25-air-pollution.csv?csvType=full"
HERE = os.path.dirname(os.path.abspath(__file__))
GREEN = "#1b5e20"
GREEN_SOFT = "#2e7d32"
RED = "#b71c1c"
COL = "Outdoor air pollution exposure (population-weighted PM2.5)"
WHO_GUIDELINE = 5.0  # WHO 2021 Air Quality Guideline, annual mean PM2.5, µg/m3
COUNTRY = "Turkey"


def pct(a, b):
    return (b - a) / a * 100.0 if a else float("nan")


def load_data():
    headers = {"User-Agent": "Mozilla/5.0"}
    df = pd.read_csv(OWID_URL, storage_options=headers)
    tr = df[df["Entity"] == COUNTRY].copy()
    tr = tr[tr[COL].notna()].sort_values("Year")
    return df, tr


def latest_value(df, entity):
    sub = df[(df["Entity"] == entity) & (df[COL].notna())].sort_values("Year")
    if sub.empty:
        return None, None
    row = sub.iloc[-1]
    return row["Year"], row[COL]


def main():
    df, tr = load_data()
    total_rows = len(df)
    n_entities = df["Entity"].nunique()

    first = tr.iloc[0]
    latest = tr.iloc[-1]
    first_year, last_year = int(first["Year"]), int(latest["Year"])
    first_val, last_val = float(first[COL]), float(latest[COL])
    change_pct = pct(first_val, last_val)

    peak_row = tr.loc[tr[COL].idxmax()]
    peak_year, peak_val = int(peak_row["Year"]), float(peak_row[COL])

    world_year, world_val = latest_value(df, "World")
    eu_year, eu_val = latest_value(df, "European Union (27)")

    vs_who = last_val / WHO_GUIDELINE
    vs_world_pct = pct(world_val, last_val) if world_val else float("nan")
    vs_eu_pct = pct(eu_val, last_val) if eu_val else float("nan")

    # ---- console output ----
    print("=" * 64)
    print(f"TURKIYE AIR QUALITY (PM2.5) ANALYSIS  ({first_year}-{last_year})")
    print("=" * 64)
    print(f"OWID dataset rows analyzed (all entities): {total_rows:,} ({n_entities} entities)")
    print(f"Turkey records with PM2.5 data: {len(tr)}  ({first_year}-{last_year})")
    print("-" * 64)
    print(f"PM2.5: {first_val:.1f} ug/m3 ({first_year}) -> {last_val:.1f} ug/m3 ({last_year})  = {change_pct:+.1f}%")
    print(f"Peak exposure: {peak_val:.1f} ug/m3 in {peak_year}")
    print(f"Latest ({last_year}) vs WHO guideline (5 ug/m3): {vs_who:.1f}x over the limit")
    if world_val:
        print(f"Latest Turkey vs World ({world_year}={world_val:.1f} ug/m3): {vs_world_pct:+.1f}%")
    if eu_val:
        print(f"Latest Turkey vs EU-27 ({eu_year}={eu_val:.1f} ug/m3): {vs_eu_pct:+.1f}%")
    print("=" * 64)

    # ---- chart ----
    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=140)
    ax.plot(tr["Year"], tr[COL], color=GREEN, linewidth=2.6, label="Turkey PM2.5")
    ax.fill_between(tr["Year"], tr[COL], color=GREEN_SOFT, alpha=0.12)
    ax.scatter([first_year, last_year], [first_val, last_val], color=GREEN, zorder=5)
    ax.annotate(f"{first_val:.1f}", (first_year, first_val),
                textcoords="offset points", xytext=(2, 10), color=GREEN, fontweight="bold")
    ax.annotate(f"{last_val:.1f} ({last_year})", (last_year, last_val),
                textcoords="offset points", xytext=(-70, 10), color=GREEN, fontweight="bold")

    ax.axhline(WHO_GUIDELINE, color=RED, linestyle="--", linewidth=1.6)
    ax.text(first_year, WHO_GUIDELINE + 0.6, f"WHO guideline ({WHO_GUIDELINE:.0f} ug/m3)",
            color=RED, fontsize=9, fontweight="bold")

    ax.set_title(f"Turkiye - Population-Weighted PM2.5 Exposure ({first_year}-{last_year})",
                 fontsize=13.5, fontweight="bold", color="#15201a")
    ax.set_ylabel("PM2.5 (ug/m3, annual mean)")
    ax.set_xlabel("Year")
    ax.set_ylim(0, max(tr[COL].max(), WHO_GUIDELINE) * 1.25)
    ax.grid(True, alpha=0.25)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    chart = os.path.join(HERE, "turkiye_pm25_trend.png")
    fig.savefig(chart)
    print(f"Saved chart: {chart}")

    # ---- processed data + findings ----
    tr_out = tr[["Year", COL]].rename(columns={COL: "pm25_ugm3"})
    tr_out.to_csv(os.path.join(HERE, "turkiye_pm25_processed.csv"), index=False)

    with open(os.path.join(HERE, "FINDINGS.md"), "w", encoding="utf-8") as f:
        f.write(f"# Key Findings - Turkiye Air Quality / PM2.5 Exposure ({first_year}-{last_year})\n\n")
        f.write(f"- Analyzed the full OWID PM2.5 air pollution dataset (**{total_rows:,} rows**, "
                f"{n_entities} entities incl. countries and regions) and isolated "
                f"**{len(tr)} years** of Turkey records ({first_year}-{last_year}).\n")
        f.write(f"- Turkey's population-weighted PM2.5 exposure **{'rose' if change_pct >= 0 else 'fell'} "
                f"{change_pct:+.1f}%** - from {first_val:.1f} ug/m3 in {first_year} to "
                f"{last_val:.1f} ug/m3 in {last_year}.\n")
        f.write(f"- Peak exposure was **{peak_val:.1f} ug/m3 in {peak_year}**.\n")
        f.write(f"- The {last_year} value is **{vs_who:.1f}x the WHO Air Quality Guideline** "
                f"of {WHO_GUIDELINE:.0f} ug/m3 (annual mean).\n")
        if world_val:
            f.write(f"- Turkey ({last_val:.1f} ug/m3, {last_year}) is **{vs_world_pct:+.1f}%** vs. the "
                    f"World average ({world_val:.1f} ug/m3, {world_year}).\n")
        if eu_val:
            f.write(f"- Turkey ({last_val:.1f} ug/m3, {last_year}) is **{vs_eu_pct:+.1f}%** vs. the "
                    f"EU-27 average ({eu_val:.1f} ug/m3, {eu_year}).\n")
    print("Saved: FINDINGS.md, turkiye_pm25_processed.csv")


if __name__ == "__main__":
    main()
