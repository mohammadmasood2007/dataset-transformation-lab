
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

folder = Path(__file__).resolve().parent
df = pd.read_csv(folder / "day02_usage.csv").set_index("Day")

# Calculate daily totals and percentages.
totals = df.sum(axis=1)
shares = df.div(totals, axis=0).fillna(0) * 100

fig, (top, bottom) = plt.subplots(2, 1, figsize=(12, 8))

# Show daily minutes and mark the busiest day.
df.plot(ax=top, marker="o", title="Daily App Usage")
top.set_ylabel("Minutes")
top.legend(ncol=4)

day = totals.idxmax()
top.annotate(
    f"Day {day}: {totals[day]} min total",
    xy=(day, df.loc[day].max()),
    xytext=(0, 20),
    textcoords="offset points",
    arrowprops={"arrowstyle": "->"}
)

# Show each app's share of daily usage.
shares.plot.bar(ax=bottom, stacked=True, title="Daily Usage Share", rot=0)
bottom.set_ylabel("Percentage")
bottom.set_ylim(0, 100)

plt.tight_layout()
plt.savefig(folder / "day02_usage_chart.png")
plt.close()