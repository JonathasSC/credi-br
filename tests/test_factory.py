import pytest
from credibr.math.calculator.factory import CalculatorFactory
from credibr.math.calculator.price import PriceCalculator
from credibr.math.calculator.sac import SacCalculator

def test_factory_create_price():
    calc = CalculatorFactory.create("price")
    assert isinstance(calc, PriceCalculator)

def test_factory_create_sac():
    calc = CalculatorFactory.create("sac")
    assert isinstance(calc, SacCalculator)

def test_factory_create_invalid():
    with pytest.raises(ValueError, match="Sistema de amortização 'invalid' não suportado."):
        CalculatorFactory.create("invalid")

def test_factory_case_insensitive():
    calc = CalculatorFactory.create("PRICE")
    assert isinstance(calc, PriceCalculator)
