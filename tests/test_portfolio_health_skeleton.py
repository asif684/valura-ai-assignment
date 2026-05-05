from src.agents.portfolio_health import run


def test_portfolio_health_empty():
    response = run({"positions": []})
    assert response["disclaimer"]