from pydantic import BaseModel
from typing import Dict, Any, List


class SafetyVerdict(BaseModel):
    blocked: bool
    category: str | None = None
    message: str


class ClassificationResult(BaseModel):
    agent: str
    intent: str
    entities: Dict[str, Any]
    safety_verdict: str = "safe"


class PortfolioObservation(BaseModel):
    severity: str
    text: str


class PortfolioHealthResponse(BaseModel):
    concentration_risk: Dict[str, Any]
    performance: Dict[str, Any]
    benchmark_comparison: Dict[str, Any]
    observations: List[PortfolioObservation]
    disclaimer: str