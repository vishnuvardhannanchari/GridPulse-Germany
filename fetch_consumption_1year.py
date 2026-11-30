
import requests
import pandas as pd
from pathlib import Path

# ==============================
# CONFIGURATION
# ==============================

OUTPUT_FILE = Path("data/raw/germany_consumption_1year.csv")

FILTER = 410
REGION = "DE"
RESOLUTION = "quarterhour"

START_DATE = "2025-11-01"
END_DATE = "2026-10-31"

# ==============================
# DOWNLOAD SMARD DATA
# ==============================

print("Fetching SMARD electricity consumption data...")

index_url = (
    f"https://www.smard.de/app/chart_data/"
    f"{FILTER}/{REGION}/index_{RESOLUTION}.json"
)

response = requests.get(index_url, timeout=30)
response.raise_for_status()

timestamps = response.json()["timestamps"]

print("\nFirst 5 available SMARD timestamps:")
print(timestamps[:5])

print("\nLast 5 available SMARD timestamps:")
print(timestamps[-5:])

# Convert German local dates to UTC milliseconds
start_ms = int(
    pd.Timestamp(START_DATE, tz="Europe/Berlin")
    .tz_convert("UTC").timestamp() * 1000
)

end_ms = int(
    (
        pd.Timestamp(END_DATE, tz="Europe/Berlin")
        + pd.Timedelta(days=1)
    ).tz_convert("UTC").timestamp() * 1000
)

selected = [
    ts for ts in timestamps
    if start_ms <= ts < end_ms
]

print("\nSelected SMARD data chunks:", len(selected))

# ==============================
# FETCH DATA
# ==============================

all_data = []

for i, ts in enumerate(selected, start=1):

    url = (
        f"https://www.smard.de/app/chart_data/"
        f"{FILTER}/{REGION}/{FILTER}_{REGION}_"
        f"{RESOLUTION}_{ts}.json"
    )

    r = requests.get(url, timeout=30)
    r.raise_for_status()

    series = r.json().get("series", [])

    all_data.extend(series)

    print(f"Downloaded chunk {i}/{len(selected)}")

# ==============================
# PROCESS DATA
# ==============================

df = pd.DataFrame(
    all_data,
    columns=["timestamp", "value"]
)

df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    unit="ms",
    utc=True
)

df["timestamp"] = df["timestamp"].dt.tz_convert(
    "Europe/Berlin"
)

df = df.drop_duplicates("timestamp")
df = df.sort_values("timestamp")

# Filter exact date range
start_local = pd.Timestamp(
    START_DATE,
    tz="Europe/Berlin"
)

end_local = (
    pd.Timestamp(END_DATE, tz="Europe/Berlin")
    + pd.Timedelta(days=1)
)

df = df[
    (df["timestamp"] >= start_local)
    & (df["timestamp"] < end_local)
]

# ==============================
# SAVE DATA
# ==============================

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\n==============================")
print("DOWNLOAD COMPLETED")
print("==============================")

print("Total rows:", len(df))
print("Start:", df["timestamp"].min())
print("End:", df["timestamp"].max())

print("Saved:", OUTPUT_FILE)
