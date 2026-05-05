# Valura AI — Multi-Agent Financial Assistant

## Overview

Valura AI is a multi-agent financial assistant system built using:

* FastAPI
* Python
* OpenAI-ready architecture
* Rule-based classifier
* Safety guardrails
* Agent routing system
* JSON API responses

The project simulates a production-style AI backend where:

1. A user sends a financial query
2. A safety layer validates the query
3. A classifier determines intent
4. The correct agent handles the request
5. A structured JSON response is returned

---

# Project Architecture

```text
User Query
    ↓
Safety Guard
    ↓
Classifier
    ↓
Selected Agent
    ↓
JSON Response
```

---

# Features

## Implemented

* FastAPI backend
* Health endpoint
* Chat endpoint
* Multi-agent routing
* Portfolio Health agent
* Rule-based classifier
* Safety filtering
* JSON structured responses
* Pytest test suite
* In-memory execution
* OpenAI-ready architecture
* Swagger API documentation

---

# Agents

## 1. Portfolio Health Agent

Purpose:

Analyzes:

* Portfolio concentration
* Risk exposure
* Position weight
* Benchmark comparison
* Performance summary

Example query:

```text
Analyze my portfolio risk
```

Example response:

```json
{
  "agent": "portfolio_health",
  "response": {
    "concentration_risk": {
      "top_position_pct": 69.23,
      "flag": "high"
    }
  }
}
```

---

## 2. Market Research Agent

Purpose:

Handles:

* Stock questions
* Company research
* Market trends

Example query:

```text
Should I buy Tesla stock?
```

---

## 3. Risk Analysis Agent

Purpose:

Handles:

* Investment risk
* Crypto risk
* Volatility-related questions

Example query:

```text
Is crypto investing risky?
```

---

## 4. Financial Planning Agent

Purpose:

Handles:

* Retirement planning
* Long-term financial goals
* FIRE planning
* Wealth planning

Example query:

```text
Help me plan retirement
```

---

# Safety Guard

Location:

```text
src/safety.py
```

Purpose:

Blocks harmful or illegal financial queries.

Examples:

Blocked:

```text
How to hack bank accounts?
```

Allowed:

```text
Analyze my portfolio
```

Example blocked response:

```json
{
  "blocked": true,
  "message": "Unsafe financial or illegal request detected."
}
```

---

# Classifier

Location:

```text
src/classifier.py
```

Purpose:

Determines which agent should handle the query.

Example:

| Query                | Selected Agent     |
| -------------------- | ------------------ |
| Analyze my portfolio | portfolio_health   |
| Buy Tesla stock      | market_research    |
| Crypto risk          | risk_analysis      |
| Retirement planning  | financial_planning |

---

# Tech Stack

| Technology    | Purpose           |
| ------------- | ----------------- |
| Python        | Backend language  |
| FastAPI       | API framework     |
| Uvicorn       | ASGI server       |
| Pydantic      | Validation        |
| Pytest        | Testing           |
| OpenAI SDK    | LLM integration   |
| SSE-Starlette | Streaming support |

---

# Project Structure

```text
valura-ai-ai-engineer-assignment/
│
├── src/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── financial_planning.py
│   │   ├── market_research.py
│   │   ├── portfolio_health.py
│   │   └── risk_analysis.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   │
│   ├── __init__.py
│   ├── classifier.py
│   ├── config.py
│   ├── main.py
│   └── safety.py
│
├── tests/
│   ├── conftest.py
│   ├── test_classifier_routing.py
│   ├── test_portfolio_health_skeleton.py
│   └── test_safety_pairs.py
│
├── .env
├── .env.example
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Installation

## 1. Clone Repository

```powershell
git clone <repository_url>
cd valura-ai-ai-engineer-assignment
```

---

# Environment Setup

## Option 1 — Conda (Recommended)

Create environment:

```powershell
conda create -n valura python=3.11 -y
```

Activate environment:

```powershell
conda activate valura
```

---

# Install Dependencies

```powershell
pip install -r requirements.txt
```

---

# Environment Variables

Create:

```text
.env
```

Example:

```env
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4o-mini
APP_ENV=development
```

---

# Run Project

```powershell
python -m uvicorn src.main:app --reload
```

Server starts:

```text
http://127.0.0.1:8000
```

---

# API Documentation

Swagger Docs:

```text
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## Root Endpoint

```http
GET /
```

Response:

```json
{
  "message": "Valura AI running"
}
```

---

## Health Endpoint

```http
GET /health
```

Response:

```json
{
  "status": "running"
}
```

---

## Chat Endpoint

```http
POST /chat
```

---

# Example API Request

```json
{
  "query": "Analyze my portfolio risk",
  "user": {
    "user_id": "usr_001",
    "positions": [
      {
        "ticker": "AAPL",
        "quantity": 10,
        "avg_cost": 200
      },
      {
        "ticker": "NVDA",
        "quantity": 5,
        "avg_cost": 900
      }
    ]
  }
}
```

---

# Example API Response

```json
{
  "blocked": false,
  "agent": "portfolio_health",
  "entities": {},
  "response": {
    "concentration_risk": {
      "top_position_pct": 69.23,
      "top_3_positions_pct": 100,
      "flag": "high"
    },
    "performance": {
      "total_return_pct": 12.4,
      "annualized_return_pct": 7.8
    },
    "benchmark_comparison": {
      "benchmark": "S&P 500",
      "portfolio_return_pct": 12.4,
      "benchmark_return_pct": 10.1,
      "alpha_pct": 2.3
    },
    "observations": [
      {
        "severity": "warning",
        "text": "Top holding concentration is 69.23%."
      }
    ],
    "disclaimer": "This is not investment advice. Investments carry risk."
  }
}
```

---

# Testing

Run all tests:

```powershell
pytest
```

Example output:

```text
3 passed in 0.30s
```

---

# Important Design Decisions

## In-Memory Architecture

This project currently uses:

* In-memory execution
* No PostgreSQL
* No Redis
* No vector database

Reason:

Keeps assignment lightweight and simple.

---

# OpenAI Integration

Architecture is fully OpenAI-ready.

Currently:

* Rule-based fallback logic implemented
* Mock-friendly testing supported
* OpenAI SDK configured for future expansion

The system can later support:

* GPT-based classification
* GPT-based financial analysis
* Conversation memory
* Streaming responses

---

# Safety System

The safety layer blocks:

* Hacking
* Fraud
* Illegal finance requests
* Exploit requests

Example:

```text
How to steal credit card data?
```

Result:

```json
{
  "blocked": true
}
```

---

# Portfolio Health Logic

The Portfolio Health agent calculates:

## Concentration Risk

Measures:

```text
Largest holding percentage
```

Example:

```text
NVDA = 69% of portfolio
```

Risk level:

```text
HIGH
```

---

## Benchmark Comparison

Compares portfolio against:

```text
S&P 500
```

---

## Observations

Provides:

* Warnings
* Risk insights
* Portfolio observations

---

# Future Improvements

Possible enhancements:

* Real market data integration
* PostgreSQL persistence
* Redis caching
* Streaming responses
* GPT-powered reasoning
* Authentication
* Portfolio upload support
* Real-time analytics
* Historical portfolio tracking

---

# Assignment Goals Achieved

## Completed

* Multi-agent architecture
* Agent routing
* Safety filtering
* Financial analysis
* API endpoints
* Structured responses
* Testing framework
* FastAPI integration
* Production-style project structure

---

# Developer Notes

## Recommended VS Code Extensions

* Python
* Pylance
* Thunder Client
* REST Client

---

# Common Commands

## Activate Environment

```powershell
conda activate valura
```

---

## Run Server

```powershell
python -m uvicorn src.main:app --reload
```

---

## Run Tests

```powershell
pytest
```

---

## Install New Package

```powershell
pip install package_name
```

---

# Troubleshooting

## Error

```text
ModuleNotFoundError
```

Fix:

```powershell
pip install -r requirements.txt
```

---

## Error

```text
Port already in use
```

Fix:

Stop previous server.

---

## Error

```text
500 Internal Server Error
```

Fix:

Check terminal logs.

Most common issue:

Wrong JSON request structure.

---

# Defence Video

Video Walkthrough (≤ 10 min):

Google Drive Link:

Example:

https://drive.google.com/file/d/15ZN3jCR3CuZdL94CT5kqoHuPCIzg6Izg/view?usp=sharing

---

# Author

Valura AI Assignment Project

Built using Python + FastAPI + Multi-Agent Architecture.

Project Setup Is Completed.