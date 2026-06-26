import json
import os


def generate_report(analysis_results, metrics):
    output_dir = os.path.join("..", "Output", "Reports")
    os.makedirs(output_dir, exist_ok=True)

    report_data = {
        "analysis": analysis_results,
        "prediction_metrics": metrics,
    }
    report_path = os.path.join(output_dir, "traffic_report.json")

    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report_data, f, indent=2)

    print(f"Saved report to {report_path}")
