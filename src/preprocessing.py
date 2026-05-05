import pandas as pd


def clean_data(df):
    """
    Basic data cleaning and column name standardization.
    """

    df = df.copy()

    # Remove duplicates
    df = df.drop_duplicates()

    # Strip spaces from column names
    df.columns = df.columns.str.strip()

    # Standardize known column names
    df = df.rename(columns={
        "Lagging_Current_Reactive.Power_kVarh": "lagging_reactive_power",
        "Leading_Current_Reactive_Power_kVarh": "leading_reactive_power",
        "Lagging_Current_Power_Factor": "lagging_power_factor",
        "Leading_Current_Power_Factor": "leading_power_factor",
        "Usage_kWh": "usage_kwh",
        "CO2(tCO2)": "co2",
        "Load_Type": "load_type",
        "WeekStatus": "week_status",
        "Day_of_week": "day_of_week"
    })

    return df

def create_time_features(df):
    """
    Extract time-based features from NSM (seconds from midnight).
    """

    df = df.copy()

    # Convert seconds to hour
    df["hour"] = (df["NSM"] // 3600).astype(int)

    # Shift segmentation (industrial logic)
    def get_shift(hour):
        if 6 <= hour < 14:
            return "morning_shift"
        elif 14 <= hour < 22:
            return "afternoon_shift"
        else:
            return "night_shift"

    df["shift"] = df["hour"].apply(get_shift)

    return df

def create_efficiency_features(df):
    """
    Create features related to energy efficiency.
    """

    df = df.copy()

    df["avg_power_factor"] = (
        df["lagging_power_factor"] +
        df["leading_power_factor"]
    ) / 2

    df["reactive_power_ratio"] = (
        df["lagging_reactive_power"] +
        df["leading_reactive_power"]
    ) / (df["usage_kwh"] + 1e-6)

    return df

def encode_load_type(df):
    """
    Encode load type with business meaning.
    """

    df = df.copy()

    load_mapping = {
        "Light_Load": 1,
        "Medium_Load": 2,
        "Maximum_Load": 3
    }

    df["load_numeric"] = df["load_type"].map(load_mapping)

    return df

def estimate_energy_cost(df, price_per_kwh=0.12):
    """
    Estimate energy cost based on consumption.
    """

    df = df.copy()

    df["energy_cost"] = df["usage_kwh"] * price_per_kwh

    return df

def create_inefficiency_flag(df):
    """
    Flag potential inefficiencies.
    """

    df = df.copy()

    # Simple rule-based flag
    df["inefficient"] = (
        (df["avg_power_factor"] < 0.9) |
        (df["reactive_power_ratio"] > 0.5)
    ).astype(int)

    return df

def preprocess_pipeline(df):
    """
    Full preprocessing pipeline.
    """

    df = clean_data(df)
    df = create_time_features(df)
    df = create_efficiency_features(df)
    df = encode_load_type(df)
    df = estimate_energy_cost(df)
    df = create_inefficiency_flag(df)

    return df