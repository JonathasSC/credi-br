from typing import List

from credibr.finance.dto import AmortizationSchedule, Installment, LoanRequest
from .base import AmortizationCalculator


class SacCalculator(AmortizationCalculator):
    """
    Sistema de Amortização Constante (SAC).
    A parcela de amortização é fixa, reduzindo os juros e o valor total ao longo do tempo.
    """

    def generate_schedule(self, loan: LoanRequest) -> AmortizationSchedule:
        monthly_rate = loan.annual_rate / 12
        amortization = loan.principal / loan.months
        balance = loan.principal
        installments: List[Installment] = []
        total_payment = 0.0
        total_interest = 0.0

        for i in range(1, loan.months + 1):
            interest = balance * monthly_rate
            payment = amortization + interest
            balance -= amortization

            installments.append(
                Installment(
                    month=i,
                    payment=round(payment, 2),
                    interest=round(interest, 2),
                    amortization=round(amortization, 2),
                    balance=max(0.0, round(balance, 2)),
                )
            )
            total_payment += payment
            total_interest += interest

        return AmortizationSchedule(
            installments=installments,
            total_payment=round(total_payment, 2),
            total_interest=round(total_interest, 2),
        )
