import re

from src.models.schemas import ClassificationResult


TICKER_MAP = {
    "apple": "AAPL",
    "microsoft": "MSFT",
    "microsfot": "MSFT",
    "nvidia": "NVDA",
    "tesla": "TSLA",
    "amd": "AMD",
    "asml": "ASML",
}


def extract_tickers(query: str):
    q = query.lower()
    tickers = []

    for name, ticker in TICKER_MAP.items():
        if name in q:
            tickers.append(ticker)

    matches = re.findall(r"\b[A-Z]{2,5}\b", query)
    tickers.extend(matches)

    return list(set(tickers))


def classify(query: str, llm=None):
    q = query.lower()

    entities = {}

    tickers = extract_tickers(query)
    if tickers:
        entities["tickers"] = tickers

    if "portfolio" in q or "holdings" in q:
        return ClassificationResult(
            agent="portfolio_health",
            intent="portfolio_review",
            entities=entities,
        )

    # NEW RISK ANALYSIS CONDITION
    if (
        "risk" in q
        or "crypto" in q
        or "volatile" in q
        or "volatility" in q
    ):
        return ClassificationResult(
            agent="risk_analysis",
            intent="risk_analysis",
            entities=entities,
        )

    if "calculate" in q or "%" in q:
        return ClassificationResult(
            agent="financial_calculator",
            intent="calculation",
            entities=entities,
        )

    if "should i" in q:
        return ClassificationResult(
            agent="investment_strategy",
            intent="strategy",
            entities=entities,
        )

    if (
        "retirement" in q
        or "financial planning" in q
        or "plan" in q
    ):
        return ClassificationResult(
            agent="financial_planning",
            intent="financial_planning",
            entities=entities,
        )

    if tickers:
        return ClassificationResult(
            agent="market_research",
            intent="market_research",
            entities=entities,
        )

    return ClassificationResult(
        agent="general_query",
        intent="general",
        entities=entities,
    )