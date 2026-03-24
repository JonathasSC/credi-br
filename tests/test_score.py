from credibr.score.credit import CreditScorer

def test_credit_scorer_perfect():
    scorer = CreditScorer()
    features = {
        "income_ratio": 1.0,
        "dti": 0.0,
        "utilization": 0.0,
        "history": 1.0,
    }
    score = scorer.score(features)
    # (1 * 0.3) + (1 * 0.25) + (1 * 0.25) + (1 * 0.2) = 1.0 * 1000 = 1000
    assert score == 1000.0

def test_credit_scorer_bad():
    scorer = CreditScorer()
    features = {
        "income_ratio": 0.0,
        "dti": 1.0,
        "utilization": 1.0,
        "history": 0.0,
    }
    score = scorer.score(features)
    # (0 * 0.3) + (0 * 0.25) + (0 * 0.25) + (0 * 0.2) = 0.0 * 1000 = 0
    assert score == 0.0

def test_credit_scorer_mid():
    scorer = CreditScorer()
    features = {
        "income_ratio": 0.5,
        "dti": 0.5,
        "utilization": 0.5,
        "history": 0.5,
    }
    score = scorer.score(features)
    assert 400 < score < 600
