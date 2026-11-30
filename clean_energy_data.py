
import pandas as pd
from pathlib import Path

# --------------------------------
# FILE PATHS
# --------------------------------

INPUT_FILE = Path("data/raw/germany_energy_data.csv")

OUTPUT_FILE = Path(
    "data/processed/germany_energy_cleaned.csv"
)

REPORT_FILE = Path(
    "data/processed/data_quality_report.csv"
)

# --------------------------------
# LOAD DATA
# --------------------------------

print("Loading Germany electricity dataset...")

df = pd.read_csv(INPUT_FILE)

original_rows = len(df)

print("Original Rows:", original_rows)

# --------------------------------
# DATA TYPE CONVERSION
# --------------------------------

df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    utc=True,
    errors="coerce"
)

df["value"] = pd.to_numeric(
    df["value"],
    errors="coerce"
)

# --------------------------------
# DATA QUALITY CHECKS
# --------------------------------

missing_timestamps = df["timestamp"].isna().sum()

missing_values = df["value"].isna().sum()

duplicate_rows = df.duplicated().sum()

negative_values = (df["value"] < 0).sum()

# --------------------------------
# CLEANING
# --------------------------------

df = df.dropna(
    subset=["timestamp", "value", "energy_type"]
)

df = df.drop_duplicates()

# Negative values are flagged, not automatically deleted.
# They may require investigation depending on the metric.

# --------------------------------
# SORT DATA
# --------------------------------

df = df.sort_values(
    ["energy_type", "timestamp"]
)

# --------------------------------
# SAVE CLEANED DATA
# --------------------------------

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(
    OUTPUT_FILE,
    index=False
)

# --------------------------------
# DATA QUALITY REPORT
# --------------------------------

report = pd.DataFrame({
    "metric": [
        "Original Rows",
        "Cleaned Rows",
        "Removed Rows",
        "Missing Timestamps",
        "Missing Values",
        "Duplicate Rows",
        "Negative Measurements"
    ],
    "value": [
        original_rows,
        len(df),
        original_rows - len(df),
        missing_timestamps,
        missing_values,
        duplicate_rows,
        negative_values
    ]
})

report.to_csv(
    REPORT_FILE,
    index=False
)

# --------------------------------
# RESULTS
# --------------------------------

print("\nDATA CLEANING COMPLETED")

print("Original Rows:", original_rows)

print("Cleaned Rows:", len(df))

print("\nData Quality Report:")
print(report)

print("\nCleaned Dataset Preview:")
print(df.head(10))

print("\nSaved Files:")
print(OUTPUT_FILE)
print(REPORT_FILE)
