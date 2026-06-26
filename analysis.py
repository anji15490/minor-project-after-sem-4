import pandas as pd


def run_analysis(df: pd.DataFrame) -> dict:
    """Compute summary statistics and traffic pattern insights."""
    summary = {
        "total_records": len(df),
        "average_vehicle_count": df["vehicle_count"].mean(),
        "average_speed": df["average_speed"].mean(),
        "peak_hour": int(df.groupby("hour")["vehicle_count"].mean().idxmax()),
        "incident_rate": float(df["incident"].mean()),
        "location_summary": df.groupby("location")["vehicle_count"].mean().to_dict(),
    }
    return summary


def get_top_locations(df: pd.DataFrame, n: int = 3) -> pd.DataFrame:
    return df.groupby("location")["vehicle_count"].mean().sort_values(ascending=False).head(n).reset_index()
