from credibr.finance.dto import LoanRequest
from credibr.math.calculator.sac import SacCalculator

def test_sac_schedule_generation():
    calc = SacCalculator()
    loan = LoanRequest(principal=1000.0, annual_rate=0.12, months=2)
    schedule = calc.generate_schedule(loan)
    
    assert len(schedule.installments) == 2
    # No SAC, a amortização é fixa: 1000 / 2 = 500
    assert schedule.installments[0].amortization == 500.0
    assert schedule.installments[1].amortization == 500.0
    
    # Parcelas são decrescentes
    assert schedule.installments[0].payment > schedule.installments[1].payment
    
    # Saldo final zero
    assert schedule.installments[-1].balance == 0.0
