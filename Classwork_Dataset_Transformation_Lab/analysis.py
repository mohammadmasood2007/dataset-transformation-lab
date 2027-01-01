from pathlib import Path
import pandas as pd
import numpy as np

# Loading data
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "day02_usage.csv"

df = pd.read_csv(CSV_PATH)

# Convert columns to NumPy arrays
tochat = df["Chat"].to_numpy()
tovideo = df["Video"].to_numpy()
tostudy = df["Study"].to_numpy()
togames = df["Games"].to_numpy()#data type = int 64

# Length of each array
print(len(tochat))
print(len(tovideo))
print(len(tostudy))
print(len(togames))

# Total minutes
total_minutes_chat = tochat.sum()
total_minutes_video = tovideo.sum()
total_minutes_study = tostudy.sum()
total_minutes_games = togames.sum()

# Average minutes
avg_chat = tochat.mean().round(1)
avg_video = round(tovideo.mean(), 1)
avg_study = tostudy.mean().round(1)
avg_games = togames.mean().round(1)

# Print totals
print(f"Total Chat Minutes: {total_minutes_chat}")
print(f"Total Video Minutes: {total_minutes_video}")
print(f"Total Study Minutes: {total_minutes_study}")
print(f"Total Games Minutes: {total_minutes_games}")

# Print averages
print(f"Average Chat Minutes: {avg_chat}")
print(f"Average Video Minutes: {avg_video}")
print(f"Average Study Minutes: {avg_study}")
print(f"Average Games Minutes: {avg_games}")


difference = tostudy - togames
print(difference)

print(difference.argmax())
print(difference.argmin())

