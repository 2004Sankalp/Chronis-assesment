from dataclasses import dataclass

@dataclass
class Insight:
    user_id: str
    metric: str
    message: str
    confidence: float
    evidence: str