TREND_THRESHOLD = 10

def detect_trend(old_avg, new_avg):

    if old_avg == 0:
        return None, 0

    change = ((new_avg - old_avg) / old_avg) * 100

    if change >= TREND_THRESHOLD:
        return "improving", change

    if change <= -TREND_THRESHOLD:
        return "declining", change

    return None, change


def analyze_metric(user_df, metric):

    user_df = user_df.sort_values("date")

    first_week = user_df.head(7)
    last_week = user_df.tail(7)

    old_avg = first_week[metric].mean()
    new_avg = last_week[metric].mean()

    trend, change = detect_trend(
        old_avg,
        new_avg
    )

    return {
        "old_avg": old_avg,
        "new_avg": new_avg,
        "trend": trend,
        "change": change
    }