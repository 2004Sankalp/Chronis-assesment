import pandas as pd

from src.anomaly_detector import detect_anomalies

def test_anomaly_detection():

    df = pd.DataFrame({
        "steps": [
            8000,
            8200,
            7900,
            2500
        ]
    })

    result = detect_anomalies(
        df,
        "steps"
    )

    assert isinstance(result, list)