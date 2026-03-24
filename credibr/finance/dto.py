from dataclasses import dataclass
from typing import List


@dataclass
class LoanRequest:
    principal: float
    annual_rate: float
    months: int


@dataclass
class Installment:
    month: int
    payment: float
    interest: float
    amortization: float
    balance: float


@dataclass
class AmortizationSchedule:
    installments: List[Installment]
    total_payment: float
    total_interest: float


@dataclass
class LoanResult:
    monthly_payment: float
    total_payment: float
    total_interest: float
