from pathlib import Path

import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
df = pd.read_csv(folder / "day02_usage.csv").set_index("Day")

# Find the longest streak where Study beat Video.
wins = (df["Study"] > df["Video"]).to_numpy()
changes = np.diff(np.r_[0, wins, 0])
starts = np.flatnonzero(changes == 1)
ends = np.flatnonzero(changes == -1)

if starts.size:
    i = (ends - starts).argmax()
    print("Longest streak:", ends[i] - starts[i], "days")
    print("From Day", df.index[starts[i]], "to Day", df.index[ends[i] - 1])
else:
    print("No streak")

# Rank apps by how much their usage changes on weekends.
weekend = (df.index % 7 == 6) | (df.index % 7 == 0)
swing = df[weekend].mean() - df[~weekend].mean()

print("Weekend change in minutes per day:")
print(swing.sort_values(key=abs, ascending=False).round(1))