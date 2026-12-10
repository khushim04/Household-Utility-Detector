
import pandas as pd


def detect_column_anomalies(df, column, output_column):
    """
    Detect unusual values using the IQR method.
    """

    result = df.copy()

    q1 = result[column].quantile(0.25)
    q3 = result[column].quantile(0.75)

    iqr = q3 - q1

    lower_limit = q1 - (1.5 * iqr)
    upper_limit = q3 + (1.5 * iqr)

    result[output_column] = (
        (result[column] < lower_limit)
        | (result[column] > upper_limit)
    )

    return result


def detect_electricity_anomalies(utility_df):
    result = detect_column_anomalies(
        utility_df,
        "electricity_kwh",
        "electricity_anomaly"
    )

    result["electricity_status"] = result[
        "electricity_anomaly"
    ].map({
        True: "Unusual Consumption",
        False: "Normal Consumption"
    })

    return result


def detect_water_anomalies(utility_df):
    result = detect_column_anomalies(
        utility_df,
        "water_liters",
        "water_anomaly"
    )

    result["water_status"] = result[
        "water_anomaly"
    ].map({
        True: "Unusual Consumption",
        False: "Normal Consumption"
    })

    return result


def detect_all_anomalies(utility_df):
    result = detect_electricity_anomalies(utility_df)

    water_result = detect_water_anomalies(utility_df)

    result["water_anomaly"] = water_result["water_anomaly"]
    result["water_status"] = water_result["water_status"]

    result["overall_anomaly"] = (
        result["electricity_anomaly"]
        | result["water_anomaly"]
    )

    return result
