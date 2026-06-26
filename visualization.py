import os
import matplotlib.pyplot as plt
import seaborn as sns


def plot_summary(df, analysis_results):
    output_dir = os.path.join("..", "Output", "Graphs")
    os.makedirs(output_dir, exist_ok=True)

    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df, x="hour", y="vehicle_count", hue="location", marker="o")
    plt.title("Average Vehicle Count by Hour")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "vehicle_count_by_hour.png"))
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.histplot(df["average_speed"], bins=10, kde=True)
    plt.title("Distribution of Average Speed")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "average_speed_distribution.png"))
    plt.close()

    print(f"Saved graphs to {output_dir}")
