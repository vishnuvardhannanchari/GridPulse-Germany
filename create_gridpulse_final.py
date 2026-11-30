
import pandas as pd
from pathlib import Path

print("=" * 50)
print("GRIDPULSE GERMANY - FINAL DATASET")
print("=" * 50)

# Load datasets
generation = pd.read_csv(
    "data/processed/germany_generation_cleaned.csv",
    encoding="utf-8"
)

consumption = pd.read_csv(
    "data/processed/germany_consumption_cleaned.csv",
    encoding="utf-8"
)

print("Generation rows:", len(generation))
print("Consumption rows:", len(consumption))


# German number conversion
def german_to_number(series):
    return pd.to_numeric(
        series.astype(str)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False),
        errors="coerce"
    )


# Generation timestamps
generation["timestamp"] = pd.date_range(
    start="2025-10-31 23:00:00",
    periods=len(generation),
    freq="15min",
    tz="UTC"
)


# Consumption timestamps
consumption["timestamp"] = pd.to_datetime(
    consumption["timestamp"],
    utc=True
)


# Generation column mapping
mapping = {
    "Biomasse": "biomass",
    "Wasserkraft": "hydro",
    "Wind Offshore": "wind_offshore",
    "Wind Onshore": "wind_onshore",
    "Photovoltaik": "solar",
    "Sonstige Erneuerbare": "other_renewables",
    "Kernenergie": "nuclear",
    "Braunkohle": "lignite",
    "Steinkohle": "hard_coal",
    "Erdgas": "natural_gas",
    "Pumpspeicher": "pumped_storage",
    "Sonstige Konventionelle": "other_conventional"
}


# Rename columns
rename = {}

for col in generation.columns:
    for keyword, new_name in mapping.items():
        if keyword in col:
            rename[col] = new_name
            break

generation.rename(columns=rename, inplace=True)


# Validate columns
required = list(mapping.values())

missing = [
    col for col in required
    if col not in generation.columns
]

if missing:
    raise ValueError(
        f"Missing generation columns: {missing}"
    )



# Convert German formatted values correctly
for col in required:
    generation[col] = german_to_number(
        generation[col]
    )

# Nuclear generation: "-" means no generation
generation["nuclear"] = generation["nuclear"].fillna(0)



# Consumption preparation
consumption.rename(
    columns={"value": "consumption_mwh"},
    inplace=True
)

consumption = consumption[
    ["timestamp", "consumption_mwh"]
]


# Select generation columns
generation = generation[
    ["timestamp"] + required
]


# Merge datasets
final = generation.merge(
    consumption,
    on="timestamp",
    how="left"
)

print("Merged rows:", len(final))


# Renewable generation
renewable = [
    "biomass",
    "hydro",
    "wind_offshore",
    "wind_onshore",
    "solar",
    "other_renewables"
]

conventional = [
    "nuclear",
    "lignite",
    "hard_coal",
    "natural_gas",
    "other_conventional"
]


# Calculate energy totals
final["renewable_generation_mwh"] = (
    final[renewable].sum(axis=1)
)

final["conventional_generation_mwh"] = (
    final[conventional].sum(axis=1)
)

final["total_generation_mwh"] = (
    final["renewable_generation_mwh"]
    + final["conventional_generation_mwh"]
)


# Renewable percentage
final["renewable_share_pct"] = (
    final["renewable_generation_mwh"]
    / final["total_generation_mwh"].replace(
        0, float("nan")
    )
    * 100
)


# Time features
final["timestamp_utc"] = final["timestamp"]

final["timestamp"] = final["timestamp"].dt.tz_convert(
    "Europe/Berlin"
)

final["date"] = final["timestamp"].dt.date
final["hour"] = final["timestamp"].dt.hour
final["month"] = final["timestamp"].dt.month
final["year"] = final["timestamp"].dt.year


# Save dataset
output = Path(
    "data/processed/gridpulse_final_dataset.csv"
)

output.parent.mkdir(
    parents=True,
    exist_ok=True
)

final.to_csv(
    output,
    index=False
)


# Validation
print("\n" + "=" * 50)
print("DATASET VALIDATION")
print("=" * 50)

print("Rows:", len(final))

print(
    "Generation missing values:",
    final[required].isna().sum().sum()
)

print(
    "Missing consumption:",
    final["consumption_mwh"].isna().sum()
)

print(
    "Average renewable share:",
    round(final["renewable_share_pct"].mean(), 2),
    "%"
)

print(
    "Average generation:",
    round(final["total_generation_mwh"].mean(), 2),
    "MWh"
)

print("\nFirst 5 rows:")
print(
    final[
        [
            "biomass",
            "hydro",
            "wind_onshore",
            "solar",
            "renewable_generation_mwh",
            "total_generation_mwh",
            "renewable_share_pct"
        ]
    ].head().to_string()
)

print("\nSUCCESS")
print("Saved:", output)
