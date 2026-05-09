# Technical Documentation: AI Stock Research Agent

## Overview
The AI Stock Research Agent is a multi-agent system designed to provide comprehensive stock analysis by combining technical, fundamental, and sentiment data. It uses a modular architecture where specialized agents handle different aspects of the research process.

## System Architecture
The project is structured into several key layers:
1.  **Frontend**: A Streamlit-based web interface for user interaction.
2.  **Agents**: Specialized Python modules that orchestrate specific analysis tasks.
3.  **Tools**: Utility functions for data fetching, indicator calculation, and machine learning inference.
4.  **Pipelines**: (In progress) LangGraph-based workflows for complex reasoning.

---

## Full Analysis Flow
1.  **User Input**: The user enters a stock ticker (e.g., `AAPL`) in the Streamlit frontend.
2.  **Orchestration**: The frontend triggers three parallel/sequential analysis paths:
    *   **Technical Analysis**: Fetches historical price data and calculates indicators like RSI, MACD, and Bollinger Bands.
    *   **Fundamental Analysis**: Retrieves company financial metrics (P/E ratio, ROE, Debt-to-Equity) to score the company's health.
    *   **Sentiment Analysis**: Fetches recent news headlines and uses a NLP model to determine market mood.
3.  **Data Aggregation**: Results from all agents are returned as JSON objects and displayed in the UI.

---

## Tools & Technologies Used

### 1. Data Fetching Tools & Data Sources
*   **yfinance**: Fetches historical price data, dividends, and company metadata from **Yahoo Finance**.
*   **Finnhub API**: Used in `tools/news_fetcher.py` to retrieve real-time global stock market news and company profiles from **Finnhub.io**.
*   **SEC-API**: (Integrated in `tools/sec_parser.py`) For parsing official financial filings (10-K, 10-Q) directly from the **U.S. Securities and Exchange Commission (SEC)**.
*   **Alpha Vantage**: (Referenced in `requirements.txt`) Alternative source for real-time and historical stock data.

### 2. Analysis & Processing Tools
*   **Pandas & NumPy**: Core libraries for data manipulation and numerical analysis.
*   **Pandas-TA / TA-Lib**: Used in `tools/indicators.py` to calculate technical signals like RSI, MACD, and Bollinger Bands.
*   **Hugging Face Transformers**: Powers `tools/sentiment_model.py` using pre-trained NLP models (e.g., **FinBERT** or **DistilRoBERTa**) for financial sentiment classification.
*   **Scikit-learn**: Used for basic predictive modeling and data preprocessing.

### 3. Frameworks
*   **Streamlit**: Provides the interactive dashboard.
*   **LangGraph**: Used in `pipelines/` to manage the state and flow between different agents (Reasoning, Risk, etc.).
*   **FastAPI**: (In `api/main.py`) Provides a RESTful interface for the agent's capabilities.

### 4. Database & Infrastructure
*   **PostgreSQL with PGVector**: For storing and searching vector embeddings of financial reports.
*   **Docker**: Containerization for consistent deployment across environments.

---

## Agent Descriptions
*   **Technical Agent**: Focuses on price action and momentum.
*   **Fundamental Agent**: Evaluates value and growth metrics.
*   **Sentiment Agent**: Gauges public and news-driven perception.
*   **Reasoning Agent**: (Advanced) Uses LLMs to synthesize data from all other agents into a final recommendation.
