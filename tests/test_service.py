from credibr.finance import AmortizationService, AmortizationSystem, LoanRequest

def test_service_get_price_schedule():
    loan = LoanRequest(principal=1000, annual_rate=0.12, months=12)
    schedule = AmortizationService.get_schedule(loan, AmortizationSystem.PRICE)
    assert len(schedule.installments) == 12
    assert schedule.installments[0].payment == schedule.installments[-1].payment

def test_service_get_sac_schedule():
    loan = LoanRequest(principal=1000, annual_rate=0.12, months=12)
    schedule = AmortizationService.get_schedule(loan, AmortizationSystem.SAC)
    assert len(schedule.installments) == 12
    assert schedule.installments[0].payment > schedule.installments[-1].payment
