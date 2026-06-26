import pandas as pd


def load_traffic_data(path: str) -> pd.DataFrame:
    """Load traffic sensor data from a CSV file."""
    df = pd.read_csv(path, parse_dates=["timestamp"] )
    df.columns = df.columns.str.strip()
    return df
