import random


def get_mock_price(ticker: str):
    return round(random.uniform(100, 500), 2)