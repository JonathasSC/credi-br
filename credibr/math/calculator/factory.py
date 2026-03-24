from typing import Dict, Type

from .base import AmortizationCalculator
from .price import PriceCalculator
from .sac import SacCalculator


class CalculatorFactory:
    _map: Dict[str, Type[AmortizationCalculator]] = {
        "price": PriceCalculator,
        "sac": SacCalculator,
    }

    @classmethod
    def create(cls, system: str) -> AmortizationCalculator:
        calculator_class = cls._map.get(system.lower())
        if not calculator_class:
            raise ValueError(f"Sistema de amortização '{system}' não suportado.")
        return calculator_class()
