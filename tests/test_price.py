from credibr.finance.dto import LoanRequest
from credibr.math.calculator.price import PriceCalculator

def test_price_monthly_payment():
    payment = PriceCalculator.calculate_monthly_payment(10000, 0.12, 12)
    assert round(payment, 2) == 888.49

def test_price_schedule_generation():
    calc = PriceCalculator()
    loan = LoanRequest(principal=1000.0, annual_rate=0.12, months=2)
    schedule = calc.generate_schedule(loan)
    
    assert len(schedule.installments) == 2
    assert schedule.installments[0].payment == schedule.installments[1].payment
    assert schedule.installments[-1].balance == 0.0
    assert schedule.total_payment > 1000.0
