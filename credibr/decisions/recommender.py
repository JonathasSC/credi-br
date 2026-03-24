from typing import Any, Dict


class CreditRecommender:
    """
    Sistema parametrizável para recomendação de crédito e cálculo de score.
    """

    def __init__(self, config: Dict[str, float] | None = None):
        """
        Inicializa o recomendador com pesos configuráveis.

        :param config: Dicionário com pesos para cada critério.
                       Padrão: {
                           "income_weight": 0.4,
                           "debt_weight": 0.3,
                           "history_weight": 0.3
                       }
        """
        self.config = config or {
            "income_weight": 0.4,
            "debt_weight": 0.3,
            "history_weight": 0.3,
        }

    def calculate_score(self, client_data: Dict[str, Any]) -> float:
        """
        Calcula o score de crédito do cliente (0 a 1000).

        :param client_data: Dados do cliente contendo:
                            - income: Renda mensal
                            - monthly_expenses: Despesas mensais
                            - credit_history_score: Score de 0 a 1 (histórico)
        :return: Score final entre 0 e 1000.
        """
        income = client_data.get("income", 0.0)
        expenses = client_data.get("monthly_expenses", 0.0)
        history = client_data.get("credit_history_score", 0.5)

        # 1. Relação Renda/Despesa (0 a 1)
        # Se as despesas forem > 70% da renda, o score diminui
        income_ratio = 1.0 - (min(expenses / income, 1.0) if income > 0 else 1.0)

        # 2. Score de Histórico (já vem de 0 a 1)
        history_score = max(0.0, min(history, 1.0))

        # 3. Capacidade de Pagamento (Simples)
        # Valor arbitrário baseado na renda absoluta para este exemplo
        payment_capacity = min(income / 10000.0, 1.0)

        score_raw = (
            (income_ratio * self.config["income_weight"])
            + (history_score * self.config["history_weight"])
            + (payment_capacity * self.config["debt_weight"])
        )

        return round(score_raw * 1000, 2)

    def recommend(self, client_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Gera uma recomendação de crédito baseada no score calculado.
        """
        score = self.calculate_score(client_data)

        if score >= 700:
            status = "APPROVED"
            message = "Crédito aprovado com taxas preferenciais."
        elif score >= 500:
            status = "MANUAL_REVIEW"
            message = "Necessário revisão manual para aprovação."
        else:
            status = "DENIED"
            message = "Crédito negado no momento."

        return {
            "score": score,
            "status": status,
            "message": message,
        }
