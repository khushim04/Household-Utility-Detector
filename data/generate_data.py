
import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

DAYS = 120
ELECTRICITY_RATE = 7.5
WATER_RATE_PER_LITER = 0.02

dates = pd.date_range(
    end=pd.Timestamp.today().normalize(),
    periods=DAYS,
    freq="D"
)

appliances = {
    "AC": {"power": 1500, "hours": 5.0, "variation": 1.5},
    "Refrigerator": {"power": 150, "hours": 8.0, "variation": 0.5},
    "Geyser": {"power": 2000, "hours": 0.8, "variation": 0.3},
    "Fan": {"power": 75, "hours": 10.0, "variation": 2.0},
    "Television": {"power": 100, "hours": 4.0, "variation": 1.0},
    "Washing Machine": {"power": 500, "hours": 0.7, "variation": 0.4},
    "Lighting": {"power": 120, "hours": 6.0, "variation": 1.0}
}

utility_records = []
appliance_records = []

spike_days = {35, 82, 105}

for i, date in enumerate(dates):
    total_electricity = 0

    for appliance, spec in appliances.items():
        hours = np.random.normal(
            spec["hours"],
            spec["variation"]
        )

        hours = max(0.1, min(hours, 24))

        if i in spike_days and appliance in ["AC", "Geyser"]:
            hours = min(hours + 3, 24)

        energy = (spec["power"] * hours) / 1000
        total_electricity += energy

        appliance_records.append({
            "date": date,
            "appliance": appliance,
            "rated_power_w": spec["power"],
            "hours_used": round(hours, 2),
            "energy_kwh": round(energy, 3)
        })

    total_electricity += np.random.uniform(0.2, 0.6)

    water = np.random.normal(450, 35)
    water = max(200, water)

    if i in spike_days:
        water *= 2.1

    electricity_bill = total_electricity * ELECTRICITY_RATE
    water_bill = water * WATER_RATE_PER_LITER

    utility_records.append({
        "date": date,
        "electricity_kwh": round(total_electricity, 3),
        "water_liters": round(water, 2),
        "electricity_bill_inr": round(electricity_bill, 2),
        "water_bill_inr": round(water_bill, 2),
        "demo_spike_label": int(i in spike_days)
    })

utility_df = pd.DataFrame(utility_records)
appliance_df = pd.DataFrame(appliance_records)

utility_path = RAW_DIR / "daily_utility.csv"
appliance_path = RAW_DIR / "appliance_usage.csv"

utility_df.to_csv(utility_path, index=False)
appliance_df.to_csv(appliance_path, index=False)

print("\nDATASET GENERATION SUCCESSFUL")

print("\nDaily Utility Dataset:")
print(utility_df.head())

print("\nAppliance Dataset:")
print(appliance_df.head())

print("\nDataset Shapes:")
print("Utility:", utility_df.shape)
print("Appliances:", appliance_df.shape)

print("\nInjected spike days:")
print(
    utility_df.loc[
        utility_df["demo_spike_label"] == 1,
        ["date", "electricity_kwh", "water_liters"]
    ]
)

print("\nFiles saved successfully:")
print(utility_path)
print(appliance_path)
