"""
Financial stability of Uzbekneftegaz JSC, 2021-2024.

Bachelor's thesis analysis by Amir Anvarov
(Branch of the University of Oil and Gas (NRU) named after I.M. Gubkin, Tashkent).

Reads the CSV files in data/, computes the headline indicators
(revenue structure and growth, liquidity ratios vs norms, Altman Z-score
zone, balance-sheet structure, modelled effect of proposed measures),
prints a summary and saves charts to figures/.

Data were transcribed from the thesis defence slides, based on public
financial reports of Uzbekneftegaz JSC. Monetary values are in billion
Uzbek som (bln UZS) unless stated otherwise.

Interactive version: https://amir-anvarov.github.io/thesis/financial-stability.html
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
FIGURES = BASE / "figures"
FIGURES.mkdir(exist_ok=True)

COLORS = ["#1b2a4a", "#3d6390", "#5b9e6f", "#e07b39", "#e3b505", "#7d5ba6", "#8fa8c4"]


def load(name: str) -> pd.DataFrame:
    return pd.read_csv(DATA / name)


def revenue() -> None:
    df = load("revenue_by_segment.csv")
    totals = df[df.segment == "TOTAL"].set_index("year")["revenue_bln_uzs"]
    segments = df[df.segment != "TOTAL"]
    pivot = segments.pivot(index="year", columns="segment", values="revenue_bln_uzs")

    growth = (totals.iloc[-1] / totals.iloc[0] - 1) * 100
    print(f"Total revenue {totals.index[0]}->{totals.index[-1]}: "
          f"{totals.iloc[0]:,.0f} -> {totals.iloc[-1]:,.0f} bln UZS ({growth:+.1f}%)")
    shares_2024 = segments[segments.year == 2024].sort_values("share_pct", ascending=False)
    print("Revenue shares 2024 (%):")
    print(shares_2024[["segment", "share_pct"]].to_string(index=False))

    order = shares_2024["segment"].tolist()
    ax = pivot[order].plot(kind="bar", stacked=True, color=COLORS, figsize=(9, 5))
    ax.set_ylabel("bln UZS")
    ax.set_xlabel("")
    ax.set_title("Uzbekneftegaz revenue by segment, 2021-2024")
    ax.legend(fontsize=8, loc="upper left")
    plt.tight_layout()
    plt.savefig(FIGURES / "revenue_by_segment.png", dpi=150)
    plt.close()


def liquidity() -> None:
    df = load("liquidity_ratios.csv")
    print("\nLiquidity ratios vs normative lower bounds:")
    print(df.pivot(index="year", columns="ratio", values="value").to_string())
    below = df[df.meets_norm == 0]
    print(f"Observations below norm: {len(below)} of {len(df)}")

    fig, ax = plt.subplots(figsize=(9, 5))
    for i, (ratio, group) in enumerate(df.groupby("ratio")):
        ax.plot(group.year, group.value, marker="o", color=COLORS[i], label=ratio)
        ax.axhline(group.norm_lower_bound.iloc[0], color=COLORS[i],
                   linestyle="--", linewidth=1)
    ax.set_ylabel("ratio")
    ax.set_xticks(sorted(df.year.unique()))
    ax.set_title("Liquidity ratios (dashed = normative lower bound)")
    ax.legend(fontsize=9)
    plt.tight_layout()
    plt.savefig(FIGURES / "liquidity_ratios.png", dpi=150)
    plt.close()


def altman_z() -> None:
    df = load("altman_z.csv")
    print("\nAltman Z-score (five-factor model):")
    print(df.to_string(index=False))

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.axhspan(0, 1.23, color="#c0392b", alpha=0.08)
    ax.axhline(1.23, color="#c0392b", linestyle="--", label="critical level 1.23")
    ax.plot(df.year, df.z_score, marker="o", color="#c0392b", linewidth=2.5,
            label="Altman Z")
    for _, row in df.iterrows():
        ax.annotate(f"{row.z_score:.2f}", (row.year, row.z_score),
                    textcoords="offset points", xytext=(0, -18), ha="center")
    ax.set_ylim(0, 2)
    ax.set_xticks(df.year)
    ax.set_title("Altman Z-score: crisis (unstable) zone below 1.23")
    ax.legend(fontsize=9)
    plt.tight_layout()
    plt.savefig(FIGURES / "altman_z.png", dpi=150)
    plt.close()


def balance_structure() -> None:
    df = load("balance_structure.csv")
    fig, axes = plt.subplots(1, 2, figsize=(11, 5), sharey=True)
    for ax, side in zip(axes, ["Assets", "Liabilities"]):
        pivot = (df[df.side == side]
                 .pivot(index="year", columns="item", values="share_pct_of_balance"))
        pivot.plot(kind="bar", stacked=True, ax=ax, color=COLORS, legend=False)
        ax.set_title(side)
        ax.set_xlabel("")
        ax.set_ylabel("% of balance" if side == "Assets" else "")
        ax.legend(fontsize=8)
    fig.suptitle("Balance-sheet structure, 2021-2024")
    plt.tight_layout()
    plt.savefig(FIGURES / "balance_structure.png", dpi=150)
    plt.close()

    equity_2024 = df[(df.item == "Equity") & (df.year == 2024)]["share_pct_of_balance"].iloc[0]
    print(f"\nEquity share of balance in 2024: {equity_2024:.1f}%")


def measures() -> None:
    effect = load("measures_effect.csv")
    effect["change"] = effect["after"] - effect["before"]
    print("\nModelled effect of proposed measures:")
    print(effect.to_string(index=False))

    ax = effect.set_index("indicator")[["before", "after"]].plot(
        kind="bar", color=["#b9c9dc", "#1b2a4a"], figsize=(9, 5))
    ax.set_ylabel("ratio")
    ax.set_xlabel("")
    ax.set_title("Indicators before / after proposed measures")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(FIGURES / "measures_effect.png", dpi=150)
    plt.close()


def key_figures() -> None:
    df = load("key_figures.csv")
    print("\nKey figures, 2021 vs 2024:")
    print(df.to_string(index=False))


if __name__ == "__main__":
    revenue()
    liquidity()
    altman_z()
    balance_structure()
    measures()
    key_figures()
    print(f"\nCharts saved to {FIGURES}/")
