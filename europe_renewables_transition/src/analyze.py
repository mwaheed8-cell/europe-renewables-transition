from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "raw" / "eu27_renewable_energy_share_2000_2021.csv")
df["change_percentage_points"] = (df["renewable_share_2021_pct"] - df["renewable_share_2000_pct"]).round(1)
df["relative_change_pct"] = (
    (df["renewable_share_2021_pct"] / df["renewable_share_2000_pct"] - 1) * 100
).where(df["renewable_share_2000_pct"] > 0).round(1)

df.sort_values("renewable_share_2021_pct", ascending=False).to_csv(
    ROOT / "transformations" / "eu27_ranked_2021.csv", index=False
)
df.sort_values("change_percentage_points", ascending=False).to_csv(
    ROOT / "transformations" / "eu27_change_ranked.csv", index=False
)

ranked = df.sort_values("renewable_share_2021_pct")
plt.figure(figsize=(10.5, 8))
bars = plt.barh(ranked.country, ranked.renewable_share_2021_pct)
for bar, value in zip(bars, ranked.renewable_share_2021_pct):
    plt.text(value + .6, bar.get_y() + bar.get_height()/2, f"{value:.1f}%", va="center", fontsize=8)
plt.xlim(0, 66)
plt.xlabel("Renewable energy consumption (% of total final energy consumption)")
plt.title("Sweden leads the EU-27; Malta and the Netherlands are lowest (2021)", loc="left", weight="bold")
plt.grid(axis="x", alpha=.22)
plt.tight_layout()
plt.savefig(ROOT / "charts" / "chart1_ranked_2021_matplotlib.png", dpi=220, bbox_inches="tight")
plt.close()

change_sorted = df.sort_values("change_percentage_points")
plt.figure(figsize=(10.5, 8))
for i, r in enumerate(change_sorted.itertuples()):
    plt.plot([r.renewable_share_2000_pct, r.renewable_share_2021_pct], [i, i], color="#9AA7B4", lw=2)
    plt.scatter(r.renewable_share_2000_pct, i, color="#607D8B", s=28, zorder=3)
    plt.scatter(r.renewable_share_2021_pct, i, color="#0B5A7A", s=34, zorder=3)
plt.yticks(range(len(change_sorted)), change_sorted.country)
plt.xlim(-1, 66)
plt.xlabel("Renewable energy consumption (% of total final energy consumption)")
plt.title("Every EU country increased its renewable share between 2000 and 2021", loc="left", weight="bold")
plt.grid(axis="x", alpha=.22)
plt.tight_layout()
plt.savefig(ROOT / "charts" / "chart3_dumbbell_2000_2021_matplotlib.png", dpi=220, bbox_inches="tight")
plt.close()
