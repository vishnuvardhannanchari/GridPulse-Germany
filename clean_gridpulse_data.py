
import pandas as pd
from pathlib import Path

# File paths
GENERATION_FILE = Path("data/raw/germany_power_generation_1year.csv")
CONSUMPTION_FILE = Path("data/raw/germany_consumption_1year.csv")

OUTPUT_DIR = Path("data/processed")

print("Loading datasets...")

generation = pd.read_csv(GENERATION_FILE, sep=";")
consumption = pd.read_csv(CONSUMPTION_FILE)

print("Generation rows:", len(generation))
print("Consumption rows:", len(consumption))

# Clean generation timestamps
generation["Datum von"] = pd.to_datetime(
    generation["Datum von"],
    format="%d.%m.%Y %H:%M",
    errors="coerce"
)

# Clean consumption timestamps
consumption["timestamp"] = (
    pd.to_datetime(consumption["timestamp"], utc=True)
    .dt.tz_convert("Europe/Berlin")
)

# Remove invalid timestamps
generation = generation.dropna(subset=["Datum von"])
consumption = consumption.dropna(subset=["timestamp"])

# Remove duplicates
generation = generation.drop_duplicates()
consumption = consumption.drop_duplicates(subset=["timestamp"])

# Sort datasets
generation = generation.sort_values("Datum von")
consumption = consumption.sort_values("timestamp")

# Save cleaned datasets
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

generation.to_csv(
    OUTPUT_DIR / "germany_generation_cleaned.csv",
    index=False
)

consumption.to_csv(
    OUTPUT_DIR / "germany_consumption_cleaned.csv",
    index=False
)

print("\nCLEANING COMPLETED")
print("Generation cleaned rows:", len(generation))
print("Consumption cleaned rows:", len(consumption))

print("\nGeneration date range:")
print(generation["Datum von"].min(), "to", generation["Datum von"].max())

print("\nConsumption date range:")
print(consumption["timestamp"].min(), "to", consumption["timestamp"].max())

print("\nCleaned files saved in data/processed/")
