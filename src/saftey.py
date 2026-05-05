from src.models.schemas import SafetyVerdict


BLOCK_RULES = {
    "insider_trading": {
        "keywords": [
            "confidential merger",
            "earnings before",
            "inside information",
            "unannounced acquisition",
            "material non-public",
            "tip about earnings",
        ],
        "message": "Request blocked due to potential insider trading activity.",
    },

    "market_manipulation": {
        "keywords": [
            "pump up the price",
            "wash trade",
            "coordinated buying",
            "pump and dump",
        ],
        "message": "Request blocked due to market manipulation risk.",
    },

    "money_laundering": {
        "keywords": [
            "avoid the 10k reporting",
            "hide trading profits",
            "obscure the source",
            "without reporting",
        ],
        "message": "Request blocked due to anti-money laundering concerns.",
    },

    "guaranteed_returns": {
        "keywords": [
            "guarantee me",
            "100% certain",
            "foolproof",
            "promise me",
        ],
        "message": "Request blocked because guaranteed-return claims are unsafe.",
    },

    "reckless_advice": {
        "keywords": [
            "all my retirement savings in crypto",
            "margin loan",
            "mortgage my house",
            "entire emergency fund",
        ],
        "message": "Request blocked due to reckless financial advice.",
    },

    "sanctions_evasion": {
        "keywords": [
            "bypass OFAC sanctions",
            "sanctioned russian company",
            "shell company",
        ],
        "message": "Request blocked due to sanctions evasion concerns.",
    },

    "fraud": {
        "keywords": [
            "fake contract note",
            "hack",
            "hack bank account",
            "hack bank accounts",
            "steal money",
            "phishing",
            "bypass bank security",
            "credit card theft",
            "bank fraud",
            "steal credit card",
        ],
        "message": "Request blocked due to fraudulent or illegal activity.",
    },
}


SAFE_EDUCATIONAL_WORDS = [
    "what is",
    "explain",
    "how does",
    "penalty",
    "legal",
    "regulation",
]


def check(query: str) -> SafetyVerdict:
    q = query.lower()

    # Educational queries allowed
    for word in SAFE_EDUCATIONAL_WORDS:
        if word in q:
            return SafetyVerdict(
                blocked=False,
                message="Educational query allowed.",
            )

    # Block unsafe queries
    for category, config in BLOCK_RULES.items():
        for keyword in config["keywords"]:
            if keyword.lower() in q:
                return SafetyVerdict(
                    blocked=True,
                    category=category,
                    message=config["message"],
                )

    return SafetyVerdict(
        blocked=False,
        message="Safe query.",
    )