from credibr.finance.dto import LoanRequest, LoanResult
from credibr.math.calculator.price import PriceCalculator


class LoanCalculator:
    """
    Calculadora de empréstimo (alto nível).
    Por padrão utiliza o sistema PRICE para o resumo inicial.
    """

    def calculate(self, loan: LoanRequest) -> LoanResult:
        """
        Calcula o resumo do empréstimo.
        """
        payment = PriceCalculator.calculate_monthly_payment(
            loan.principal, loan.annual_rate, loan.months
        )

        total_payment = payment * loan.months
        total_interest = total_payment - loan.principal

        return LoanResult(
            monthly_payment=round(payment, 2),
            total_payment=round(total_payment, 2),
            total_interest=round(total_interest, 2),
        )
