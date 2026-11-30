
import pandas as pd

generation = pd.read_csv(
    "data/processed/germany_generation_cleaned.csv"
)

consumption = pd.read_csv(
    "data/processed/germany_consumption_cleaned.csv"
)

generation["Datum von"] = pd.to_datetime(
    generation["Datum von"]
)

consumption["timestamp"] = pd.to_datetime(
    consumption["timestamp"],
    utc=True
).dt.tz_convert("Europe/Berlin")
print("GENERATION")
print("First:", generation["Datum von"].min())
print("Last:", generation["Datum von"].max())
print("Rows:", len(generation))

print("\nCONSUMPTION")
print("First:", consumption["timestamp"].min())
print("Last:", consumption["timestamp"].max())
print("Rows:", len(consumption))

print("\nChecking missing timestamps...")

gen_times = set(generation["Datum von"])
con_times = set(
    consumption["timestamp"].dt.tz_localize(None)
)

missing = sorted(gen_times - con_times)

print("Missing consumption intervals:", len(missing))
print("\nFirst 10 missing intervals:")
print(missing[:10])
print(missing[:10])
