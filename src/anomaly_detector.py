def detect_anomalies(user_df, metric):

    mean = user_df[metric].mean()
    std = user_df[metric].std()

    anomalies = []

    if std == 0:
        return anomalies

    for _, row in user_df.iterrows():

        z_score = (
            row[metric] - mean
        ) / std

        if abs(z_score) > 2:

            anomalies.append({
                "date": row["date"],
                "value": row[metric],
                "z_score": round(z_score, 2)
            })

    return anomalies