from typing import Any, Dict

from credibr.engine.decision import DecisionEngine
from credibr.engine.feature import FeatureEngine

from credibr.score.credit import CreditScorer


class CreditEngine:
    def __init__(self):
        self.feature_engine = FeatureEngine()
        self.scorer = CreditScorer()
        self.decision_engine = DecisionEngine()

    def run(self, client_data: Dict[str, Any]) -> Dict[str, Any]:
        features = self.feature_engine.transform(client_data)
        score = self.scorer.score(features)
        decision = self.decision_engine.decide(score, features)

        return {
            "score": score,
            "decision": decision["status"],
            "reason": decision["reason"],
            "features": features,
        }