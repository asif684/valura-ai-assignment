from src.agents.portfolio_health import run as portfolio_run
from src.agents.stub_agent import run as stub_run


IMPLEMENTED_AGENTS = {
    "portfolio_health": portfolio_run,
}


def route(classification, user=None):
    if classification.agent in IMPLEMENTED_AGENTS:
        return IMPLEMENTED_AGENTS[classification.agent](user)

    return stub_run(classification.agent, classification)