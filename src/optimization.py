import pandas as pd


def calculate_energy_deviation(df):
    """
    Compare actual energy consumption with predicted/expected consumption.
    """

    df = df.copy()

    df["energy_deviation_kwh"] = df["usage_kwh"] - df["predicted_usage_kwh"]

    df["deviation_pct"] = (
        df["energy_deviation_kwh"] / (df["predicted_usage_kwh"] + 1e-6)
    ) * 100

    return df


def flag_excess_consumption(df, threshold_pct=15):
    """
    Flag observations where actual consumption is significantly higher than expected.
    """

    df = df.copy()

    df["excess_consumption_flag"] = (
        df["deviation_pct"] > threshold_pct
    ).astype(int)

    return df


def estimate_excess_cost(df, price_per_kwh=0.12):
    """
    Estimate additional cost caused by excess energy consumption.
    """

    df = df.copy()

    df["excess_kwh"] = df["energy_deviation_kwh"].clip(lower=0)
    df["excess_cost"] = df["excess_kwh"] * price_per_kwh

    return df


def generate_recommendation(row):
    """
    Generate rule-based business recommendations.
    """

    if row["excess_consumption_flag"] == 0:
        return "No action required"

    if row["shift"] == "night_shift":
        return "Investigate idle equipment and apply shutdown policy"

    if row["avg_power_factor"] < 90:
        return "Improve power factor correction"

    if row["reactive_power_ratio"] > 0.5:
        return "Reduce reactive power losses"

    if row["load_type"] == "Light_Load":
        return "Review low-load energy usage"

    return "Review production process and optimize energy scheduling"


def apply_decision_layer(df):
    """
    Full optimization / decision-support pipeline.
    """

    df = calculate_energy_deviation(df)
    df = flag_excess_consumption(df)
    df = estimate_excess_cost(df)

    df["recommendation"] = df.apply(generate_recommendation, axis=1)

    return df