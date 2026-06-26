import pandas as pd


def preprocess_traffic_data(df: pd.DataFrame) -> pd.DataFrame:
    """Perform basic cleaning and feature engineering."""
    df = df.copy()
    df = df.dropna()
    df["hour"] = df["timestamp"].dt.hour
    df["day_of_week"] = df["timestamp"].dt.day_name()
    df["weather"] = df["weather"].astype(str).str.title()
    df["incident"] = df["incident"].astype(int)
    return df
