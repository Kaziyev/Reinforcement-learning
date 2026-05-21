import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


DATA_PATH = Path("data/evaluation_results_dr0.csv")
OUTPUT_DIR = Path("figures")


def plot_metric(df, metric, ylabel, filename):
    plt.figure(figsize=(6, 4))
    plt.bar(df["method"], df[metric])
    plt.ylabel(ylabel)
    plt.title(ylabel)
    plt.tight_layout()

    output_path = OUTPUT_DIR / filename
    plt.savefig(output_path, dpi=300)
    plt.close()

    print(f"Saved: {output_path}")


def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Data file not found: {DATA_PATH}")

    OUTPUT_DIR.mkdir(exist_ok=True)

    df = pd.read_csv(DATA_PATH)

    plot_metric(
        df,
        "target_reach_rate_percent",
        "Target Reach Rate (%)",
        "target_reach_rate.png"
    )

    plot_metric(
        df,
        "failure_rate_percent",
        "Failure Rate (%)",
        "failure_rate.png"
    )

    plot_metric(
        df,
        "mean_steps_to_reach",
        "Mean Steps to Reach",
        "mean_steps_to_reach.png"
    )

    plot_metric(
        df,
        "mean_final_distance_m",
        "Mean Final Distance (m)",
        "mean_final_distance.png"
    )

    plot_metric(
        df,
        "mean_forward_command_mps",
        "Mean Forward Command (m/s)",
        "mean_forward_command.png"
    )

    plot_metric(
        df,
        "mean_abs_yaw_command_radps",
        "Mean Absolute Yaw Command (rad/s)",
        "mean_abs_yaw_command.png"
    )


if __name__ == "__main__":
    main()