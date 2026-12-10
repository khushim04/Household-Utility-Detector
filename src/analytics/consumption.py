
import pandas as pd


def get_utility_summary(utility_df):
    """
    Calculate overall electricity and water consumption statistics.
    """

    summary = {
        "total_electricity": round(
            utility_df["electricity_kwh"].sum(), 2
        ),
        "average_electricity": round(
            utility_df["electricity_kwh"].mean(), 2
        ),
        "maximum_electricity": round(
            utility_df["electricity_kwh"].max(), 2
        ),
        "total_water": round(
            utility_df["water_liters"].sum(), 2
        ),
        "average_water": round(
            utility_df["water_liters"].mean(), 2
        ),
        "maximum_water": round(
            utility_df["water_liters"].max(), 2
        ),
        "total_electricity_bill": round(
            utility_df["electricity_bill_inr"].sum(), 2
        ),
        "total_water_bill": round(
            utility_df["water_bill_inr"].sum(), 2
        )
    }

    summary["total_bill"] = round(
        summary["total_electricity_bill"]
        + summary["total_water_bill"],
        2
    )

    return summary


def get_appliance_summary(appliance_df):
    """
    Calculate appliance-wise electricity consumption.
    """

    appliance_summary = (
        appliance_df.groupby("appliance")
        .agg(
            total_energy_kwh=("energy_kwh", "sum"),
            average_daily_energy=("energy_kwh", "mean"),
            average_hours_used=("hours_used", "mean")
        )
        .reset_index()
    )

    appliance_summary = appliance_summary.round(2)

    appliance_summary = appliance_summary.sort_values(
        by="total_energy_kwh",
        ascending=False
    )

    return appliance_summary


def get_daily_costs(utility_df):
    """
    Calculate the combined daily electricity and water bill.
    """

    daily_costs = utility_df[
        [
            "date",
            "electricity_bill_inr",
            "water_bill_inr"
        ]
    ].copy()

    daily_costs["total_bill_inr"] = (
        daily_costs["electricity_bill_inr"]
        + daily_costs["water_bill_inr"]
    )

    return daily_costs


def get_highest_consumption_days(utility_df):
    """
    Identify the days with the highest electricity and water usage.
    """

    highest_electricity = utility_df.loc[
        utility_df["electricity_kwh"].idxmax()
    ]

    highest_water = utility_df.loc[
        utility_df["water_liters"].idxmax()
    ]

    return {
        "electricity_date": highest_electricity["date"],
        "electricity_kwh": highest_electricity["electricity_kwh"],
        "water_date": highest_water["date"],
        "water_liters": highest_water["water_liters"]
    }
