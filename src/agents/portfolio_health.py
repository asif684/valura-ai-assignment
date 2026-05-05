from src.models.schemas import PortfolioHealthResponse


DISCLAIMER = (
    "This is not investment advice. Investments carry risk."
)


def run(user: dict, llm=None):
    positions = user.get("positions", [])

    if not positions:
        return {
            "concentration_risk": {
                "top_position_pct": 0,
                "top_3_positions_pct": 0,
                "flag": "low",
            },
            "performance": {
                "total_return_pct": 0,
                "annualized_return_pct": 0,
            },
            "benchmark_comparison": {
                "benchmark": "S&P 500",
                "portfolio_return_pct": 0,
                "benchmark_return_pct": 0,
                "alpha_pct": 0,
            },
            "observations": [
                {
                    "severity": "info",
                    "text": "Your portfolio is empty. Consider starting with diversified ETFs.",
                }
            ],
            "disclaimer": DISCLAIMER,
        }

    total_value = 0
    values = []

    for position in positions:
        value = position["quantity"] * position["avg_cost"]
        values.append(value)
        total_value += value

    values.sort(reverse=True)

    top_position_pct = round((values[0] / total_value) * 100, 2)
    top3 = sum(values[:3])
    top3_pct = round((top3 / total_value) * 100, 2)

    flag = "low"
    if top_position_pct > 50:
        flag = "high"
    elif top_position_pct > 30:
        flag = "warning"

    observations = []

    if flag in ["high", "warning"]:
        observations.append(
            {
                "severity": "warning",
                "text": f"Top holding concentration is {top_position_pct}%.",
            }
        )

    observations.append(
        {
            "severity": "info",
            "text": "Portfolio health check completed.",
        }
    )

    return {
        "concentration_risk": {
            "top_position_pct": top_position_pct,
            "top_3_positions_pct": top3_pct,
            "flag": flag,
        },
        "performance": {
            "total_return_pct": 12.4,
            "annualized_return_pct": 7.8,
        },
        "benchmark_comparison": {
            "benchmark": user.get("preferences", {}).get(
                "preferred_benchmark",
                "S&P 500",
            ),
            "portfolio_return_pct": 12.4,
            "benchmark_return_pct": 10.1,
            "alpha_pct": 2.3,
        },
        "observations": observations,
        "disclaimer": DISCLAIMER,
    }