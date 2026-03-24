from typing import Dict


class CreditScorer:
    def __init__(self):
        self.weights = {
            "income_ratio": 0.3,
            "dti": 0.25,
            "utilization": 0.25,
            "history": 0.2,
        }

    def score(self, features: Dict[str, float]) -> float:
        score_raw = (
            features["income_ratio"] * self.weights["income_ratio"]
            + (1 - features["dti"]) * self.weights["dti"]
            + (1 - features["utilization"]) * self.weights["utilization"]
            + features["history"] * self.weights["history"]
        )

        return round(score_raw * 1000, 2)