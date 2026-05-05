from src.classifier import classify


def test_classifier_market_research():
    result = classify("Tell me about Apple")
    assert result.agent == "market_research"