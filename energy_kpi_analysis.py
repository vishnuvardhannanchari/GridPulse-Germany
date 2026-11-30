
import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/germany_energy_cleaned.csv")

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

# Separate energy types
wind = df[df["energy_type"] == "wind_onshore"]["value"]
solar = df[df["energy_type"] == "solar"]["value"]
demand = df[df["energy_type"] == "electricity_demand"]["value"]

# Calculate KPIs
kpis = {
    "Average Wind Generation (MW)": wind.mean(),
    "Average Solar Generation (MW)": solar.mean(),
    "Average Electricity Demand (MW)": demand.mean(),
    "Peak Electricity Demand (MW)": demand.max(),
    "Peak Wind Generation (MW)": wind.max(),
    "Peak Solar Generation (MW)": solar.max(),
}

# Calculate renewable generation and ratio
renewable_total = wind.sum() + solar.sum()
demand_total = demand.sum()

kpis["Renewable-to-Demand Ratio (%)"] = (
    renewable_total / demand_total * 100
    if demand_total > 0 else 0
)

# Create KPI report
kpi_report = pd.DataFrame(
    list(kpis.items()),
    columns=["KPI", "Value"]
)

# Save report
output_folder = Path("reports")
output_folder.mkdir(exist_ok=True)

kpi_report.to_csv(
    "reports/energy_kpi_report.csv",
    index=False
)

# Display results
print("\n===== GERMANY ENERGY KPI REPORT =====")
print(kpi_report.to_string(index=False))

print("\nKPI report saved successfully!")
print("Location: reports/energy_kpi_report.csv")