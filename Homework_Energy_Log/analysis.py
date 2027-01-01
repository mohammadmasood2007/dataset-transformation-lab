from pathlib import Path

import numpy as np
import pandas as pd

# Load the focus scores.
folder = Path(__file__).resolve().parent
data_path = folder / "day02_hw_energy.csv"
if not data_path.is_file():
    raise FileNotFoundError(
        f"Input file not found: {data_path}. Run generator.py first to create it."
    )

df = pd.read_csv(data_path).set_index("Day")

days = df.index.to_numpy()
slots = df.columns.to_numpy()
scores = df.to_numpy()

# Calculate each slot's share of the day's total.
totals = scores.sum(axis=1)
shares = np.divide(
    scores * 100,
    totals[:, None],
    out=np.zeros_like(scores, dtype=float),
    where=totals[:, None] != 0
)

# Count how many days each slot had the highest score.
winners = scores[totals > 0].argmax(axis=1)
days_won = np.bincount(winners, minlength=len(slots))

# Treat days 6 and 7 of each week as weekends.
weekend = np.isin(days % 7, [6, 0])

# Create one summary row per time slot.
summary = pd.DataFrame({
    "Slot": slots,
    "Total": scores.sum(axis=0),
    "Average": scores.mean(axis=0).round(1),
    "Peak_score": scores.max(axis=0),
    "Peak_day": days[scores.argmax(axis=0)],
    "Avg_share_pct": shares.mean(axis=0).round(2),
    "Days_won": days_won,
    "Weekend_avg": scores[weekend].mean(axis=0).round(1),
    "Weekday_avg": scores[~weekend].mean(axis=0).round(1)
})

summary.to_csv(folder / "day02_hw_summary.csv", index=False)
print(summary.to_string(index=False))
print("Summary shape:", summary.shape)
print("Best day:", days[totals.argmax()])