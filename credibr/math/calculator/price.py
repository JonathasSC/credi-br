from typing import List

from credibr.finance.dto import AmortizationSchedule, Installment, LoanRequest
from .base import AmortizationCalculator


class PriceCalculator(AmortizationCalculator):
    """
    Sistema Francês de Amortização (Tabela PRICE).
    As prestações são fixas ao longo de todo o período.
    """

    @staticmethod
    def calculate_monthly_payment(
        principal: float, annual_rate: float, months: int
    ) -> float:
        if annual_rate == 0:
            return principal / months

        monthly_rate = annual_rate / 12
        payment = (
            principal
            * (monthly_rate * (1 + monthly_rate) ** months)
            / ((1 + monthly_rate) ** months - 1)
        )
        return payment

    def generate_schedule(self, loan: LoanRequest) -> AmortizationSchedule:
        monthly_rate = loan.annual_rate / 12
        payment = self.calculate_monthly_payment(
            loan.principal, loan.annual_rate, loan.months
        )

        balance = loan.principal
        installments: List[Installment] = []
        total_interest = 0.0

        for i in range(1, loan.months + 1):
            interest = balance * monthly_rate
            amortization = payment - interest
            balance -= amortization

            # Ajuste de arredondamento no último mês
            if i == loan.months:
                if abs(balance) < 1.0:
                    amortization += balance
                    balance = 0.0

            installments.append(
                Installment(
                    month=i,
                    payment=round(payment, 2),
                    interest=round(interest, 2),
                    amortization=round(amortization, 2),
                    balance=max(0.0, round(balance, 2)),
                )
            )
            total_interest += interest

        total_payment = payment * loan.months

        return AmortizationSchedule(
            installments=installments,
            total_payment=round(total_payment, 2),
            total_interest=round(total_interest, 2),
        )
