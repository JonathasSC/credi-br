from typing import Dict, Any


class FeatureEngine:
    def transform(self, data: Dict[str, Any]) -> Dict[str, float]:
        income = data.get("income", 0.0)
        expenses = data.get("monthly_expenses", 0.0)
        total_debt = data.get("total_debt", 0.0)
        credit_limit = data.get("credit_limit", 1.0)
        history = data.get("credit_history_score", 0.5)

        dti = total_debt / income if income > 0 else 1.0
        utilization = total_debt / credit_limit if credit_limit > 0 else 1.0
        income_ratio = 1.0 - min(expenses / income, 1.0) if income > 0 else 0.0

        return {
            "income_ratio": income_ratio,
            "dti": min(dti, 1.0),
            "utilization": min(utilization, 1.0),
            "history": history,
        }