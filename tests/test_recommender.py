from credibr.decisions.recommender import CreditRecommender

def test_calculate_score_perfect():
    recommender = CreditRecommender()
    client_data = {
        "income": 10000,
        "monthly_expenses": 1000,
        "credit_history_score": 1.0
    }
    score = recommender.calculate_score(client_data)
    # 0.9 * 0.4 + 1.0 * 0.3 + 1.0 * 0.3 = 0.36 + 0.3 + 0.3 = 0.96 * 1000 = 960
    assert score >= 900

def test_calculate_score_bad():
    recommender = CreditRecommender()
    client_data = {
        "income": 2000,
        "monthly_expenses": 1800,
        "credit_history_score": 0.1
    }
    score = recommender.calculate_score(client_data)
    assert score < 300

def test_recommend_approved():
    recommender = CreditRecommender()
    client_data = {
        "income": 10000,
        "monthly_expenses": 1000,
        "credit_history_score": 1.0
    }
    recommendation = recommender.recommend(client_data)
    assert recommendation["status"] == "APPROVED"
    assert recommendation["score"] >= 700

def test_custom_config():
    # Peso total focado em histórico
    custom_config = {
        "income_weight": 0.0,
        "debt_weight": 0.0,
        "history_weight": 1.0,
    }
    recommender = CreditRecommender(config=custom_config)
    client_data = {
        "income": 10000,
        "monthly_expenses": 1000,
        "credit_history_score": 0.5
    }
    score = recommender.calculate_score(client_data)
    assert score == 500.0
