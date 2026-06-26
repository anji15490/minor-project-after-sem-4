from data_loader import load_traffic_data
from preprocessing import preprocess_traffic_data
from analysis import run_analysis
from visualization import plot_summary
from prediction import train_traffic_model
from report import generate_report
from utils import ensure_output_directories


def main():
    ensure_output_directories("..")
    data_path = "../Dataset/traffic_data.csv"

    df = load_traffic_data(data_path)
    df_clean = preprocess_traffic_data(df)
    analysis_results = run_analysis(df_clean)
    plot_summary(df_clean, analysis_results)
    model, metrics = train_traffic_model(df_clean)
    generate_report(analysis_results, metrics)

    print("Traffic pattern analysis complete. See Output/Reports and Output/Graphs for results.")


if __name__ == "__main__":
    main()
