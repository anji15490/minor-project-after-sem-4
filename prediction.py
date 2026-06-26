import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score


def train_traffic_model(df):
    features = ["hour", "vehicle_count", "average_speed"]
    target = "incident"

    X = df[features]
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    metrics = {
        "mae": mean_absolute_error(y_test, y_pred),
        "r2": r2_score(y_test, y_pred),
    }

    output_dir = os.path.join("..", "Output", "Predictions")
    os.makedirs(output_dir, exist_ok=True)
    model_path = os.path.join(output_dir, "traffic_model.pkl")

    try:
        import joblib
        joblib.dump(model, model_path)
        print(f"Saved trained model to {model_path}")
    except ImportError:
        print("joblib is not installed; model file was not saved.")

    return model, metrics
