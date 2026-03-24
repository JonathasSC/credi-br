from typing import Any, Dict


class DecisionEngine:
    def __init__(self):
        self.thresholds = {
            "approved": 700,
            "manual": 500,
        }

    def decide(self, score: float, features: Dict[str, float]) -> Dict[str, Any]:
        if features["dti"] > 0.8:
            return {"status": "DENIED", "reason": "Alta dívida"}

        if features["utilization"] > 0.9:
            return {"status": "DENIED", "reason": "Limite estourado"}

        if score >= self.thresholds["approved"]:
            return {"status": "APPROVED", "reason": "Score alto"}
        
        elif score >= self.thresholds["manual"]:
            return {"status": "MANUAL_REVIEW", "reason": "Score médio"}
        
        else:
            return {"status": "DENIED", "reason": "Score baixo"}