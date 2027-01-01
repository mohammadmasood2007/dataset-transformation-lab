from pathlib import Path

import numpy as np
import pandas as pd

# Load the CSV from the same folder as this script.
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "day02_usage.csv"
df = pd.read_csv(CSV_PATH)

# Convert each app column into a NumPy array.
tochat = df["Chat"].to_numpy()
tovideo = df["Video"].to_numpy()
tostudy = df["Study"].to_numpy()
togames = df["Games"].to_numpy()

# Print the number of days, total minutes and daily average for each app.
print("Chat days:", len(tochat))
print("Video days:", len(tovideo))
print("Study days:", len(tostudy))
print("Games days:", len(togames))

print("Total Chat Minutes:", tochat.sum())
print("Total Video Minutes:", tovideo.sum())
print("Total Study Minutes:", tostudy.sum())
print("Total Games Minutes:", togames.sum())

print("Average Chat Minutes:", round(tochat.mean(), 1))
print("Average Video Minutes:", round(tovideo.mean(), 1))
print("Average Study Minutes:", round(tostudy.mean(), 1))
print("Average Games Minutes:", round(togames.mean(), 1))

# Compare study time with gaming time.
difference = tostudy - togames
days = df["Day"].to_numpy()

print("Best day:", days[difference.argmax()])
print("Worst day:", days[difference.argmin()])

# Build one table with a row for each day and a column for each app.
apps = ["Chat", "Video", "Study", "Games"]
usage = df[apps].to_numpy()
print("Usage shape:", usage.shape)

# Find each day's total and most-used app.
daily_totals = usage.sum(axis=1)
winner_indices = usage.argmax(axis=1)
winners = np.array(apps)[winner_indices]

print("Top app each day:", winners)
print("Busiest day:", days[daily_totals.argmax()])
print("Busiest day's total minutes:", daily_totals.max())

# Treat days 6 and 7 of each week as weekends.
weekend = np.isin(days % 7, [6, 0])

# Calculate each app's share of the day's total minutes.
shares = np.divide(
    usage * 100,
    daily_totals[:, None],
    out=np.zeros_like(usage, dtype=float),
    where=daily_totals[:, None] != 0
)

print("Daily percentage totals:", shares.sum(axis=1).round(2))

# Summarize all 30 days for each app.
summary = pd.DataFrame({
    "App": apps,
    "Total_min": usage.sum(axis=0),
    "Avg_per_day": usage.mean(axis=0).round(1),
    "Peak_min": usage.max(axis=0),
    "Peak_day": days[usage.argmax(axis=0)],
    "Zero_days": (usage == 0).sum(axis=0),
    "Avg_share_pct": shares.mean(axis=0).round(2),
    "Days_won": np.bincount(winner_indices, minlength=len(apps)),
    "Weekend_avg": usage[weekend].mean(axis=0).round(1),
    "Weekday_avg": usage[~weekend].mean(axis=0).round(1)
})

# Save and display the summary.
summary.to_csv(BASE_DIR / "day02_summary.csv", index=False)
print(summary.to_string(index=False))
print("Summary shape:", summary.shape)

# Report three findings from the dataset.
top_app = summary.loc[summary["Total_min"].idxmax()]
change = summary["Weekend_avg"] - summary["Weekday_avg"]
largest_change = change.abs().idxmax()

print(f"{top_app['App']} had the highest total at {top_app['Total_min']} minutes.")
print(f"The busiest day was day {days[daily_totals.argmax()]} with {daily_totals.max()} minutes.")
print(
    f"{apps[largest_change]} had the biggest weekend change: "
    f"{change.iloc[largest_change]:+.1f} minutes per day compared with weekdays."
)