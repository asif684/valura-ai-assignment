from fastapi import FastAPI
from pydantic import BaseModel

from src.classifier import classify
from src.saftey import check
from src.agents.portfolio_health import run as portfolio_run


app = FastAPI(
    title="Valura AI Assignment",
    version="1.0.0",
    description="Multi-agent financial assistant backend",
)


class ChatRequest(BaseModel):
    query: str
    user: dict


@app.get("/")
async def root():
    return {
        "message": "Valura AI running"
    }


@app.get("/health")
async def health():
    return {
        "status": "running"
    }


@app.post("/chat")
async def chat(req: ChatRequest):
    """
    Main chat endpoint
    """

    # Step 1 → Safety guard
    safety = check(req.query)

    if safety.blocked:
        return {
            "blocked": True,
            "message": safety.message,
        }

    # Step 2 → Classifier routing
    result = classify(req.query)

    # Step 3 → Agent execution
    if result.agent == "portfolio_health":
        response = portfolio_run(req.user)

        return {
            "blocked": False,
            "agent": result.agent,
            "entities": result.entities,
            "response": response,
        }

    # Placeholder agents
    return {
        "blocked": False,
        "agent": result.agent,
        "entities": result.entities,
        "response": {
            "message": f"{result.agent} agent response placeholder"
        },
    }