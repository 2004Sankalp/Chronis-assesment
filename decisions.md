decisions.md

Overview

For this task, I focused on building a simple and explainable system rather than using complex machine learning models.

The goal was to generate insights that can be easily traced back to the underlying data and explained to a user.

---

Pattern Discovery

To identify behavioral trends, I compared the first 7 days and last 7 days of data for each user.

For each metric, I calculated the average value during both periods and measured the percentage change.

A trend is reported only when the change is greater than 10% in either direction.

This approach keeps the logic simple and makes it easy to explain why a trend was detected.

---

Anomaly Detection

For anomaly detection, I used z-scores.

I calculated the mean and standard deviation for each metric and flagged observations with an absolute z-score greater than 2.

This helps identify values that are unusually high or low compared to a user's normal behavior.

I chose this method because it is lightweight, easy to implement, and easy to explain.

---

Insight Generation

Each insight includes:

* A human-readable message
* A confidence score
* Supporting evidence

Example:

Physical activity is declining.

Evidence:
Average steps changed from 8298.7 to 7426.0 (-10.5% change).

I wanted every insight to be backed by actual numbers instead of making unsupported claims.

---

Confidence Score

The confidence score is based on the size of the observed change.

Larger changes receive higher confidence scores because they are more likely to represent meaningful behavioral shifts.

The score is capped at 1.0.

The goal was not to produce a statistically rigorous probability, but rather a simple indicator of how strong the observed signal is.

---

Evidence Sufficiency

One requirement of the task was to avoid making claims when evidence is weak.

To handle this, the system does not generate an insight when the percentage change is below 5%.

In these cases, the system abstains instead of forcing a conclusion.

---

Assumptions

Some assumptions made during development:

* The data is already cleaned and correctly formatted.
* The first and last 7-day windows are sufficient for identifying short-term behavioral changes.
* User behavior is relatively stable, making z-score based anomaly detection reasonable.

---

Limitations

There are a few limitations to the current approach:

* Seasonal or cyclical behavior is not considered.
* Very gradual trends may not be detected.
* Relationships between different metrics are not analyzed.
* The anomaly detector may be less effective if the data contains many extreme values.

---

Why I Chose This Approach

I chose simple statistical techniques because they are transparent and easy to validate.

For a behavioral insight system, being able to explain *why* an insight was generated is often more valuable than using a more complex model that is harder to interpret.

The implementation is intentionally straightforward so that every insight can be traced directly back to the underlying observations.
