import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "src"
        )
    )
)

from insight_generator import generate_insight


def test_generate_insight():

    result = {
        "old_avg": 100,
        "new_avg": 80,
        "trend": "declining",
        "change": -20
    }

    insight = generate_insight(
        "U1",
        "steps",
        result
    )

    assert insight is not None
    assert insight.confidence > 0
    assert "Physical activity" in insight.message