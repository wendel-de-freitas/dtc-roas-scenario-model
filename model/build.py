#!/usr/bin/env python3
"""Paid media ROAS scenario model for a DTC brand (anonymized).

Reads model/assumptions.json, writes data/scenarios.csv and data/pacing.csv,
and renders the charts in docs/. Every number in the README comes from here.

    python3 model/build.py            # default fonts
    FONT_DIR=/path/to/ttf python3 model/build.py
"""
import csv
import json
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

ROOT = Path(__file__).resolve().parent.parent
A = json.loads((ROOT / "model" / "assumptions.json").read_text())

INK, BG, SAGE, GREEN, MUTED, WARN = "#15271B", "#F5F7F2", "#CBD6CB", "#2E7A3C", "#5C6B60", "#B4532A"


def fonts():
    d = os.environ.get("FONT_DIR")
    pick = {"display": None, "body": None, "mono": None}
    if d and Path(d).is_dir():
        for f in Path(d).glob("*.ttf"):
            fm.fontManager.addfont(str(f))
        pick = {"display": "Syne", "body": "Inter", "mono": "JetBrains Mono"}
    return pick


F = fonts()


def scenarios():
    spend, target = A["annual_paid_spend"], A["online_revenue_target"]
    aov, gm = A["average_order_value"], A["gross_margin"]
    rows = []
    for name, roas in A["scenarios"].items():
        revenue = spend * roas
        orders = revenue / aov
        rows.append({
            "scenario": name,
            "blended_roas": roas,
            "paid_revenue": round(revenue),
            "gap_to_target": round(target - revenue),
            "share_of_target_from_paid": round(revenue / target, 3),
            "orders": round(orders),
            "cac": round(spend / orders, 2),
            "contribution_after_media": round(revenue * gm - spend),
        })
    return rows


def pacing():
    spend = A["annual_paid_spend"]
    rows = []
    for q, qs in A["quarterly_pacing"].items():
        for ch, cs in A["channel_split"].items():
            rows.append({"quarter": q, "channel": ch, "spend": round(spend * qs * cs)})
    return rows


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def style(ax):
    ax.set_facecolor(BG)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(SAGE)
    ax.tick_params(colors=MUTED, length=0, labelsize=13)
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        if F["body"]:
            lab.set_fontfamily(F["body"])


def k(v):
    return f"${v / 1000:,.0f}K"


def chart_gap(rows):
    target = A["online_revenue_target"]
    fig, ax = plt.subplots(figsize=(12, 6.4), dpi=160)
    fig.patch.set_facecolor(BG)
    style(ax)
    labels = [f"{r['scenario']}\n{r['blended_roas']:.1f}x ROAS" for r in rows]
    paid = [r["paid_revenue"] for r in rows]
    gap = [max(r["gap_to_target"], 0) for r in rows]
    x = range(len(rows))
    ax.bar(x, paid, width=0.56, color=GREEN, zorder=3)
    ax.bar(x, gap, width=0.56, bottom=paid, color=BG, edgecolor=WARN, linewidth=1.6, hatch="///", zorder=3)
    ax.axhline(target, color=INK, linewidth=1.4, linestyle=(0, (4, 4)), zorder=2)
    ax.text(-0.38, target * 1.025, f"Online revenue target {k(target)}", ha="left",
            color=INK, fontsize=13, fontfamily=F["mono"])
    for i, r in enumerate(rows):
        ax.text(i, r["paid_revenue"] / 2, k(r["paid_revenue"]), ha="center", va="center", color=BG,
                fontsize=24, fontweight="bold", fontfamily=F["body"])
        if r["gap_to_target"] > 0:
            ax.text(i, r["paid_revenue"] + r["gap_to_target"] / 2, f"gap {k(r['gap_to_target'])}",
                    ha="center", va="center", color=WARN, fontsize=15, fontweight="bold",
                    fontfamily=F["body"], bbox=dict(facecolor=BG, edgecolor="none", pad=3))
    ax.set_xticks(list(x), labels)
    ax.set_yticks([])
    ax.set_ylim(0, target * 1.16)
    ax.set_title(f"What {k(A['annual_paid_spend'])} of paid media returns at three blended ROAS levels",
                 loc="left", color=INK, fontsize=19, fontweight="bold", fontfamily=F["body"], pad=22)
    fig.tight_layout()
    fig.savefig(ROOT / "docs" / "scenarios.png", facecolor=BG)
    plt.close(fig)


def chart_pacing(rows):
    quarters = list(A["quarterly_pacing"])
    channels = list(A["channel_split"])
    shades = [GREEN, "#7FA98A", SAGE]
    fig, ax = plt.subplots(figsize=(12, 5.6), dpi=160)
    fig.patch.set_facecolor(BG)
    style(ax)
    bottom = [0] * len(quarters)
    for ch, col in zip(channels, shades):
        vals = [next(r["spend"] for r in rows if r["quarter"] == q and r["channel"] == ch) for q in quarters]
        ax.bar(quarters, vals, width=0.56, bottom=bottom, color=col, label=ch, zorder=3)
        for i, v in enumerate(vals):
            ax.text(i, bottom[i] + v / 2, k(v), ha="center", va="center", fontsize=13,
                    color=BG if col == GREEN else INK, fontfamily=F["body"], fontweight="bold")
        bottom = [b + v for b, v in zip(bottom, vals)]
    for i, q in enumerate(quarters):
        ax.text(i, bottom[i] * 1.03, f"{A['quarterly_pacing'][q]:.0%} of year", ha="center", color=INK,
                fontsize=13, fontfamily=F["mono"])
    ax.set_yticks([])
    ax.set_ylim(0, max(bottom) * 1.16)
    leg = ax.legend(frameon=False, loc="upper right", fontsize=13, ncols=3)
    for t in leg.get_texts():
        t.set_color(INK)
        if F["body"]:
            t.set_fontfamily(F["body"])
    ax.set_title("Spend pacing by quarter and channel", loc="left", color=INK, fontsize=19,
                 fontweight="bold", fontfamily=F["display"], pad=22)
    fig.tight_layout()
    fig.savefig(ROOT / "docs" / "pacing.png", facecolor=BG)
    plt.close(fig)


def main():
    (ROOT / "docs").mkdir(exist_ok=True)
    s, p = scenarios(), pacing()
    write_csv(ROOT / "data" / "scenarios.csv", s)
    write_csv(ROOT / "data" / "pacing.csv", p)
    chart_gap(s)
    chart_pacing(p)
    print("break-even ROAS:", round(1 / A["gross_margin"], 2))
    for r in s:
        print(r)


if __name__ == "__main__":
    main()
