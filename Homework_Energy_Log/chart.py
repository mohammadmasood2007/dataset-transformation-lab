from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Load the focus scores.
folder = Path(__file__).resolve().parent
df = pd.read_csv(folder / "day02_hw_energy.csv").set_index("Day")

# Find the best day and calculate each slot's daily share.
totals = df.sum(axis=1)
best_day = totals.idxmax()
shares = df.div(totals, axis=0).fillna(0) * 100

fig, (top, bottom) = plt.subplots(2, 1, figsize=(12, 8))

# Plot the daily scores and mark the best day.
df.plot(ax=top, marker="o", title="Daily Focus Scores")
top.set_xlabel("Day")
top.set_ylabel("Focus score")
top.set_ylim(0, 130)
top.legend(loc="upper left", bbox_to_anchor=(1.02, 1))

top.annotate(
    f"Best day: {best_day} ({totals[best_day]} points)",
    xy=(best_day, df.loc[best_day].max()),
    xytext=(15, 25),
    textcoords="offset points",
    arrowprops={"arrowstyle": "->"}
)

# Plot each time slot's share of the daily total.
shares.plot.bar(ax=bottom, stacked=True, rot=0, title="Daily Focus Share")
bottom.set_xlabel("Day")
bottom.set_ylabel("Share (%)")
bottom.set_ylim(0, 100)
bottom.legend(loc="upper left", bbox_to_anchor=(1.02, 1))

plt.tight_layout()
plt.savefig(folder / "day02_hw_chart.png", dpi=150)
plt.close()

print("Created day02_hw_chart.png")