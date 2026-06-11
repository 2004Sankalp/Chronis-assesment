from src.pattern_detector import detect_trend

def test_improving():

    trend, _ = detect_trend(
        100,
        120
    )

    assert trend == "improving"


def test_declining():

    trend, _ = detect_trend(
        100,
        80
    )

    assert trend == "declining"