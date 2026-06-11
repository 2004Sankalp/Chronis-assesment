from models import Insight

MIN_EVIDENCE_CHANGE = 5

metric_labels = {
    "steps": "steps",
    "sleep_hours": "sleep hours",
    "screen_time_hours": "screen time hours",
    "deep_work_hours": "deep work hours",
    "exercise_minutes": "exercise minutes"
}


def calculate_confidence(change):

    confidence = min(
        abs(change) / 25,
        1.0
    )

    return float(round(confidence, 2))


def generate_insight(
    user_id,
    metric,
    result
):

    if result["trend"] is None:
        return None

    if abs(result["change"]) < MIN_EVIDENCE_CHANGE:
        return None

    confidence = calculate_confidence(
        result["change"]
    )

    evidence = (
        f"Average {metric_labels[metric]} changed "
        f"from {result['old_avg']:.1f} "
        f"to {result['new_avg']:.1f} "
        f"({result['change']:.1f}% change)."
    )

    if metric == "screen_time_hours":

        if result["trend"] == "improving":
            message = (
                "Screen time has increased over "
                "the observation period."
            )

        else:
            message = (
                "Screen time has decreased over "
                "the observation period."
            )

    elif metric == "steps":

        message = (
            f"Physical activity is "
            f"{result['trend']}."
        )

    elif metric == "sleep_hours":

        message = (
            f"Sleep duration is "
            f"{result['trend']}."
        )

    elif metric == "deep_work_hours":

        message = (
            f"Deep work is "
            f"{result['trend']}."
        )

    elif metric == "exercise_minutes":

        message = (
            f"Exercise activity is "
            f"{result['trend']}."
        )

    else:

        message = (
            f"{metric} is "
            f"{result['trend']}."
        )

    return Insight(
        user_id=user_id,
        metric=metric,
        message=message,
        confidence=confidence,
        evidence=evidence
    )