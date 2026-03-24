from abc import ABC, abstractmethod

from credibr.finance.dto import AmortizationSchedule, LoanRequest


class AmortizationCalculator(ABC):
    """
    Interface base para calculadores de amortização.
    Garante que qualquer novo sistema siga o mesmo contrato.
    """

    @abstractmethod
    def generate_schedule(self, loan: LoanRequest) -> AmortizationSchedule:
        """Gera a tabela de amortização completa."""
        pass
