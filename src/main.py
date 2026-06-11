from loader import load_data
from pattern_detector import analyze_metric
from insight_generator import generate_insight
from anomaly_detector import detect_anomalies

METRICS = [
    "steps",
    "sleep_hours",
    "screen_time_hours",
    "deep_work_hours",
    "exercise_minutes"
]

df = load_data(
    "data/Chronis_TaskA_Synthetic_Behavioral_Data_v2-2.csv"
)

for user_id in df["user_id"].unique():

    print("\n" + "=" * 60)
    print(f"USER: {user_id}")
    print("=" * 60)

    user_df = df[df["user_id"] == user_id]

    for metric in METRICS:

        result = analyze_metric(
            user_df,
            metric
        )

        insight = generate_insight(
            user_id,
            metric,
            result
        )

        if insight:

            print("\nInsight")
            print("-" * 20)
            print(f"Message: {insight.message}")
            print(f"Confidence: {insight.confidence}")
            print(f"Evidence: {insight.evidence}")

        anomalies = detect_anomalies(
            user_df,
            metric
        )

        for anomaly in anomalies:

            print("\nAnomaly Detected")
            print("-" * 20)
            print(f"Metric: {metric}")

            print(
                f"Observed value {anomaly['value']} "
                f"differs significantly from the user's "
                f"typical behavior "
                f"(z-score={anomaly['z_score']})."
            )

            print(f"Date: {anomaly['date']}")