# AI Stock Research Agent using LangGraph

## Overview

This project is an AI-powered stock research agent built using the LangGraph framework.
The system performs:

- Technical Analysis
- Fundamental Analysis
- Sentiment Analysis
- Risk & Fraud Detection
- Final AI-based Investment Reasoning

The goal is to generate explainable stock recommendations such as:

- BUY
- HOLD
- SELL

Along with:

- confidence score
- risk level
- reasoning
- sentiment summary
- fraud/risk indicators

---

# Features

## Core Features

- Multi-agent architecture using LangGraph
- Parallel stock analysis pipelines
- Technical indicator analysis
- Company fundamental analysis
- Financial risk & fraud detection
- Market sentiment analysis
- Explainable AI investment recommendations
- Historical tracking and memory
- Dashboard visualization
- Async processing pipelines

---

# System Architecture

```text
User Query
    ↓
LangGraph Orchestrator
    ↓
--------------------------------
| Technical Analysis Agent     |
| Fundamental Analysis Agent   |
| Sentiment Analysis Agent     |
| Risk/Fraud Agent             |
--------------------------------
    ↓
Scoring + Reasoning Agent
    ↓
Final Investment Report
```

---

# Recommended Tech Stack

| Component | Recommendation |
|---|---|
| Agent Framework | LangGraph |
| Backend API | FastAPI |
| Database | PostgreSQL |
| Vector Database | pgvector |
| Market Data | Yahoo Finance |
| News APIs | Finnhub / AlphaVantage |
| Sentiment Model | FinBERT |
| LLM | Gemini Flash / GPT-4.1 mini |
| Embeddings | BGE-small |
| Dashboard | Streamlit / React |
| Task Scheduling | Airflow / Cron |
| Containerization | Docker |
| Deployment | Ubuntu VPS / AWS |

---

# Project Structure

```text
stock-agent/
│
├── agents/
│   ├── technical_agent.py
│   ├── fundamental_agent.py
│   ├── sentiment_agent.py
│   ├── risk_agent.py
│   └── reasoning_agent.py
│
├── tools/
│   ├── market_data.py
│   ├── indicators.py
│   ├── news_fetcher.py
│   ├── sec_parser.py
│   └── sentiment_model.py
│
├── database/
│   ├── models.py
│   ├── schema.sql
│   └── connection.py
│
├── pipelines/
│   ├── graph.py
│   ├── state.py
│   └── workflow.py
│
├── prompts/
│   ├── reasoning_prompt.txt
│   └── summarization_prompt.txt
│
├── frontend/
│
├── api/
│   └── main.py
│
├── notebooks/
│
├── requirements.txt
├── docker-compose.yml
├── Dockerfile
└── README.md
```

---

# Development Roadmap

---

# Phase 1 — Core Infrastructure

## Goals

- Learn LangGraph basics
- Setup project structure
- Create first workflow
- Build FastAPI backend
- Configure database

## LangGraph Concepts

Learn:

- nodes
- edges
- state
- conditional routing
- memory
- parallel execution
- retries
- checkpoints

## Example Workflow

```python
START -> fetch_data -> analyze -> summarize -> END
```

---

# Phase 2 — Market Data Layer

## Goal

Collect stock market data efficiently and cheaply.

## Recommended Libraries

```python
import yfinance as yf
```

## Data to Collect

### Price Data

- OHLCV
- intraday data
- historical prices
- volume data

### Financial Data

- balance sheet
- income statement
- cash flow statement
- financial ratios
- earnings reports

### Alternative Data

- news articles
- Reddit discussions
- SEC filings
- earnings transcripts

---

# Database Schema

## Core Tables

```sql
stocks
prices
financials
news
sentiment
risk_scores
recommendations
technical_signals
```

---

# Phase 3 — Technical Analysis Agent

## Goal

Generate technical trading signals.

## Indicators

| Indicator | Purpose |
|---|---|
| RSI | Momentum |
| MACD | Trend |
| SMA/EMA | Direction |
| Bollinger Bands | Volatility |
| Volume | Confirmation |
| ATR | Volatility |
| Fibonacci Levels | Support/Resistance |

## Recommended Libraries

```python
import ta
import pandas_ta
```

## Technical Analysis Pipeline

```text
Market Data
    ↓
Indicator Calculation
    ↓
Signal Generation
    ↓
Trend Detection
    ↓
Score Aggregation
```

## Example Output

```json
{
  "trend": "bullish",
  "rsi": 68,
  "macd_signal": "buy",
  "support": 210,
  "resistance": 235,
  "volatility": "moderate"
}
```

---

# Phase 4 — Fundamental Analysis Agent

## Goal

Evaluate company financial health.

## Metrics

| Metric | Meaning |
|---|---|
| P/E Ratio | Valuation |
| ROE | Efficiency |
| Debt/Equity | Financial Risk |
| Revenue Growth | Growth |
| Free Cash Flow | Stability |
| Gross Margin | Business Quality |
| Operating Margin | Operational Efficiency |
| Current Ratio | Liquidity |

## Weighted Scoring

```python
fundamental_score = (
    roe_score * 0.2 +
    growth_score * 0.3 +
    debt_score * 0.2 +
    margin_score * 0.3
)
```

## Fundamental Pipeline

```text
Financial Statements
        ↓
Ratio Calculation
        ↓
Benchmark Comparison
        ↓
Scoring Engine
        ↓
Final Financial Health Score
```

---

# Phase 5 — Sentiment Analysis Agent

## Goal

Analyze:

- News
- Reddit
- Twitter/X
- Earnings Call Transcripts
- Analyst Reports

## Recommended Approach

Use FinBERT instead of expensive LLM calls.

## Pipeline

```text
News Fetch
   ↓
Clean Text
   ↓
FinBERT Sentiment
   ↓
Aggregate Scores
   ↓
Topic Extraction
```

## Example Output

```json
{
  "news_sentiment": "positive",
  "score": 0.74,
  "top_topics": [
      "earnings beat",
      "AI expansion"
  ]
}
```

---

# Phase 6 — Risk & Fraud Detection Agent

## Goal

Detect financial and governance risks.

## Fraud Signals

| Signal | Meaning |
|---|---|
| Sudden Debt Increase | Financial Stress |
| Cash Flow Mismatch | Possible Manipulation |
| Insider Selling | Warning Signal |
| Auditor Changes | Governance Risk |
| Revenue Anomalies | Fraud Risk |
| Legal/SEC News | Compliance Issues |
| Earnings Manipulation | Fraud Risk |
| High Volatility | Market Risk |

## Risk Score Example

```python
risk_score = (
    debt_risk +
    governance_risk +
    litigation_risk +
    volatility_risk
)
```

## Data Sources

- SEC filings
- Annual reports
- News articles
- Insider trading data
- Litigation databases

---

# Phase 7 — LangGraph Workflow

## Agent State

```python
class AgentState(TypedDict):
    ticker: str
    technical_data: dict
    fundamental_data: dict
    sentiment_data: dict
    risk_data: dict
    final_report: str
```

---

# Parallel Agent Execution

```text
START
  ↓
Fetch Market Data
  ↓
Parallel Agents
 ├── Technical
 ├── Fundamental
 ├── Sentiment
 └── Risk
  ↓
Score Aggregator
  ↓
LLM Reasoning Node
  ↓
END
```

---

# Phase 8 — Final Reasoning Agent

## Goal

Combine all analysis into a final recommendation.

## Prompt Example

```text
You are a stock research analyst.

Technical Analysis:
{technical}

Fundamental Analysis:
{fundamental}

Sentiment:
{sentiment}

Risk Analysis:
{risk}

Generate:
1. BUY/HOLD/SELL
2. Confidence score
3. Key risks
4. Summary
5. Long-term outlook
```

---

# Final Output Example

```json
{
  "ticker": "AAPL",
  "recommendation": "BUY",
  "confidence": 82,
  "risk_level": "Moderate",
  "technical_summary": "Bullish breakout above resistance",
  "fundamental_summary": "Strong revenue growth and cash flow",
  "sentiment_summary": "Positive market sentiment",
  "fraud_warnings": [],
  "final_reasoning": "Strong fundamentals with positive sentiment and bullish technical structure."
}
```

---

# API Design

## Example Endpoint

```http
POST /analyze-stock
```

## Request

```json
{
  "ticker": "AAPL"
}
```

## Response

```json
{
  "recommendation": "BUY",
  "confidence": 82,
  "summary": "Strong long-term outlook"
}
```

---

# Dashboard Features

## Recommended Frontend

- Streamlit
- React
- Next.js

## Dashboard Components

- Stock charts
- Technical indicators
- Sentiment trends
- Risk meter
- Recommendation history
- Fraud alerts
- AI explanations

---

# Cost Optimization Strategy

## DO

- Use local models for sentiment
- Cache API results
- Use async scraping
- Use rule-based scoring
- Send summarized data to LLM
- Use cheaper models for preprocessing

## DO NOT

- Send full SEC filings to GPT
- Use expensive LLMs for every article
- Create recursive agent loops
- Analyze everything with GPT
- Fetch unnecessary historical data

---

# Recommended Models

| Task | Model |
|---|---|
| Sentiment Analysis | FinBERT |
| Embeddings | BGE-small |
| Final Reasoning | Gemini Flash |
| Classification | Local models |
| Fraud Pattern Detection | Rules + Small Models |

---

# MVP (Minimum Viable Product)

## Inputs

- Stock ticker

## Initial Agents

- Technical Analysis
- Fundamental Analysis
- Sentiment Analysis

## Output

- BUY/HOLD/SELL
- Confidence Score
- Summary Explanation

---

# Future Improvements

## Advanced Features

- Portfolio optimization
- Insider trading analysis
- Options analysis
- Backtesting engine
- Reinforcement learning
- Macroeconomic analysis
- Earnings-call QA system
- AI portfolio assistant
- Automated alerts
- Multi-stock comparison

---

# Suggested Timeline

| Phase | Duration |
|---|---|
| LangGraph Basics | 1 Week |
| Data Layer | 1 Week |
| Technical Agent | 1 Week |
| Fundamental Agent | 1 Week |
| Sentiment Agent | 1 Week |
| Workflow Integration | 1 Week |
| Dashboard | 1 Week |

Estimated MVP completion:
6–8 weeks

---

# Deployment Architecture

```text
Frontend (React/Streamlit)
        ↓
FastAPI Backend
        ↓
LangGraph Workflow Engine
        ↓
---------------------------------
| Technical Agent              |
| Fundamental Agent            |
| Sentiment Agent              |
| Risk/Fraud Agent             |
---------------------------------
        ↓
PostgreSQL + pgvector
        ↓
External APIs & Market Data
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/stock-agent.git
cd stock-agent
```

## Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

## Install Requirements

```bash
pip install -r requirements.txt
```

## Run Application

```bash
uvicorn api.main:app --reload
```

---

# Example LangGraph Flow

```python
workflow = StateGraph(AgentState)

workflow.add_node("technical", technical_agent)
workflow.add_node("fundamental", fundamental_agent)
workflow.add_node("sentiment", sentiment_agent)
workflow.add_node("risk", risk_agent)
workflow.add_node("reasoning", reasoning_agent)
```

---

# Why This Project Is Strong

This project demonstrates:

- AI Engineering
- Multi-Agent Systems
- Financial Analytics
- NLP
- Data Engineering
- Workflow Orchestration
- ML Integration
- Production System Design

Excellent for:

- AI Engineer roles
- Data Scientist roles
- Quant Research
- Financial AI systems
- Agent Engineering positions

---

# License

MIT License

---

# Contributing

Pull requests and improvements are welcome.

---

# Disclaimer

This project is for educational and research purposes only.
It should not be considered financial advice.

