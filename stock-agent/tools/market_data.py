import yfinance as yf
import pandas as pd

def get_price_data(ticker: str, period: str = "1y") -> pd.DataFrame:
    """Fetches historical price data for a given stock ticker."""
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)
    if data.empty:
        raise ValueError(f"Could not fetch price data for ticker: {ticker}")
    return data

def get_company_info(ticker: str) -> dict:
    """Fetches company information for a given stock ticker."""
    stock = yf.Ticker(ticker)
    info = stock.info
    if not info or 'symbol' not in info:
        raise ValueError(f"Could not fetch company info for ticker: {ticker}")
    return info
