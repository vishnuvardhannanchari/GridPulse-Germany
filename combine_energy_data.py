
import pandas as pd
from pathlib import Path

# File paths
GENERATION_FILE = Path("data/raw/germany_power_generation_1year.csv")
CONSUMPTION_FILE = Path("data/raw/germany_consumption_1year.csv.csv")

OUTPUT_FILE = Path("data/processed/germany_energy_1year.csv")

# Load datasets
print("Loading generation data...")
generation = pd.read_csv(GENERATION_FILE, sep=";")

print("Loading consumption data...")
consumption = pd.read_csv(CONSUMPTION_FILE, sep=";")

# Convert timestamps
generation["Datum von"] = pd.to_datetime(
    generation["Datum von"],
    format="%d.%m.%Y %H:%M"
)

consumption["Datum von"] = pd.to_datetime(
    consumption["Datum von"],
    format="%d.%m.%Y %H:%M"
)

# Convert German decimal numbers
for column in generation.columns[2:]:
    generation[column] = pd.to_numeric(
        generation[column].astype(str)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False),
        errors="coerce"
    )

for column in consumption.columns[2:]:
    consumption[column] = pd.to_numeric(
        consumption[column].astype(str)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False),
        errors="coerce"
    )

# Convert consumption to hourly
consumption_hourly = (
    consumption
    .set_index("Datum von")
    .resample("h")
    .mean(numeric_only=True)
    .reset_index()
)

# Display row counts
print("\nGeneration rows:", len(generation))
print("Consumption original rows:", len(consumption))
print("Consumption hourly rows:", len(consumption_hourly))

# Display date ranges
print("\nGeneration date range:")
print(generation["Datum von"].min(), "to", generation["Datum von"].max())

print("\nConsumption date range:")
print(consumption_hourly["Datum von"].min(), "to", consumption_hourly["Datum von"].max())

print("\nHourly conversion completed!")