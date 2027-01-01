from pathlib import Path

import numpy as np
import pandas as pd

# Focus scores for each time slot
SLOTS = ["Morning", "Afternoon", "Evening", "Night"]


def build_rows(seed_text):
    seed = int.from_bytes(seed_text.encode(), "big")
    rng = np.random.default_rng(seed)

    # Generate scores from 0 to 100 for all 30 days.
    scores = rng.integers(0, 101, size=(30, len(SLOTS)))

    df = pd.DataFrame(scores, columns=SLOTS)
    df.insert(0, "Day", np.arange(1, 31))
    return df


def main():
    roll_number = input("Enter your roll number: ").strip().upper()

    if not roll_number:
        print("Please enter your roll number.")
        return

    rows = build_rows(roll_number)

    # Save the CSV beside this script.
    csv_path = Path(__file__).resolve().parent / "day02_hw_energy.csv"
    rows.to_csv(csv_path, index=False)

    print("Created day02_hw_energy.csv")
    print("Shape:", rows.shape)
    print("First 3 rows:")
    print(rows.head(3).to_string(index=False))


if __name__ == "__main__":
    main()