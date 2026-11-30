
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/germany_energy_cleaned.csv")

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

# Create output folder
Path("reports/figures").mkdir(parents=True, exist_ok=True)

# Analyze each energy type
for energy in df["energy_type"].unique():

    energy_df = df[df["energy_type"] == energy]

    plt.figure(figsize=(14, 6))

    plt.plot(
        energy_df["timestamp"],
        energy_df["value"]
    )

    plt.title(f"Germany - {energy.replace('_', ' ').title()}")
    plt.xlabel("Timestamp")
    plt.ylabel("Power (MW)")
    plt.grid(True)

    plt.tight_layout()

    filename = f"reports/figures/{energy}.png"
    plt.savefig(filename, dpi=300)

    print(f"Chart saved: {filename}")

    plt.show()

print("\nEDA completed successfully!")