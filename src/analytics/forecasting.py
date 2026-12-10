
import pandas as pd


def forecast_utility_consumption(utility_df, forecast_days=7):
    """
    Forecast electricity and water consumption
    using a 7-day moving average.
    """

    df = utility_df.copy()

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    electricity_average = df["electricity_kwh"].tail(7).mean()
    water_average = df["water_liters"].tail(7).mean()

    electricity_bill_average = (
        df["electricity_bill_inr"].tail(7).mean()
    )

    water_bill_average = (
        df["water_bill_inr"].tail(7).mean()
    )

    last_date = df["date"].max()

    forecast_dates = pd.date_range(
        start=last_date + pd.Timedelta(days=1),
        periods=forecast_days,
        freq="D"
    )

    forecast_df = pd.DataFrame({
        "date": forecast_dates,
        "predicted_electricity_kwh": round(
            electricity_average, 2
        ),
        "predicted_water_liters": round(
            water_average, 2
        ),
        "predicted_electricity_bill_inr": round(
            electricity_bill_average, 2
        ),
        "predicted_water_bill_inr": round(
            water_bill_average, 2
        )
    })

    forecast_df["predicted_total_bill_inr"] = (
        forecast_df["predicted_electricity_bill_inr"]
        + forecast_df["predicted_water_bill_inr"]
    )

    return forecast_df


def get_forecast_summary(forecast_df):
    """
    Generate a summary of forecasted consumption and costs.
    """

    return {
        "total_predicted_electricity": round(
            forecast_df["predicted_electricity_kwh"].sum(), 2
        ),
        "total_predicted_water": round(
            forecast_df["predicted_water_liters"].sum(), 2
        ),
        "total_predicted_bill": round(
            forecast_df["predicted_total_bill_inr"].sum(), 2
        )
    }
