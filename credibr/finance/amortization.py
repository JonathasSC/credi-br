from enum import Enum

from credibr.finance.dto import AmortizationSchedule, LoanRequest


class AmortizationSystem(Enum):
    PRICE = "price"
    SAC = "sac"


class AmortizationService:
    """
    Serviço de alto nível para o domínio financeiro.
    Delega a complexidade matemática para a camada de calculadores.
    """

    @classmethod
    def get_schedule(
        cls, loan: LoanRequest, system: AmortizationSystem = AmortizationSystem.PRICE
    ) -> AmortizationSchedule:
        """
        Gera a tabela de amortização utilizando a Factory para obter o calculador correto.
        """
        # Local import to break circular dependency:
        # finance.amortization -> math.calculator.factory -> math.calculator.base -> finance.dto
        from credibr.math.calculator.factory import CalculatorFactory
        
        calculator = CalculatorFactory.create(system.value)
        return calculator.generate_schedule(loan)
