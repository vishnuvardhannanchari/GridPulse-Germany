import requests
import pandas as pd
from pathlib import Path

BASE_URL = "https://www.smard.de/app/chart_data"

FILTERS = {
    "wind_onshore": 4067,
    "solar": 4068,
    "electricity_demand": 410
}


def fetch_energy_data(filter_id, energy_name):

    print(f"Fetching {energy_name}...")

    index_url = f"{BASE_URL}/{filter_id}/DE/index_quarterhour.json"

    response = requests.get(index_url, timeout=30)
    response.raise_for_status()

    timestamps = response.json()["timestamps"]

    if not timestamps:
        print("No timestamps available")
        return pd.DataFrame()

    latest_timestamp = timestamps[-1]

    data_url = (
        f"{BASE_URL}/{filter_id}/DE/"
        f"{filter_id}_DE_quarterhour_{latest_timestamp}.json"
    )

    response = requests.get(data_url, timeout=30)
    response.raise_for_status()

    data = response.json()["series"]

    df = pd.DataFrame(data, columns=["timestamp", "value"])

    df["timestamp"] = pd.to_datetime(
        df["timestamp"], unit="ms", utc=True
    )

    df["energy_type"] = energy_name

    return df


def main():

    all_data = []

    for name, filter_id in FILTERS.items():

        df = fetch_energy_data(filter_id, name)

        if not df.empty:
            all_data.append(df)

    if not all_data:
        print("No data collected")
        return

    result = pd.concat(all_data, ignore_index=True)

    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    result.to_csv(
        output_dir / "germany_energy_data.csv",
        index=False
    )

    print("\nSUCCESS: Germany energy data downloaded!")

    print("\nData preview:")
    print(result.head(10))

    print("\nTotal rows:", len(result))


if __name__ == "__main__":
    main()
