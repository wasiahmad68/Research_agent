import pandas as pd
from tools.market_data import get_price_data
from tools.indicators import calculate_technical_indicators

def run_technical_analysis(ticker: str) -> dict:
    """Runs the technical analysis for a given stock ticker."""
    try:
        # Fetch price data
        price_data = get_price_data(ticker)

        # Calculate technical indicators
        indicator_data = calculate_technical_indicators(price_data)

        # Generate a summary
        latest_data = indicator_data.iloc[-1]
        latest_dict = latest_data.to_dict()

        def safe_value(column: str, default=None):
            return latest_dict.get(column, default)

        close_price = latest_dict.get('Close', float('nan'))
        support = safe_value('BBL_20_2.0', safe_value('BBL_5_2.0', close_price))
        resistance = safe_value('BBU_20_2.0', safe_value('BBU_5_2.0', close_price))
        volatility = safe_value('ATRr_14', safe_value('ATR_14', 0))

        summary = {
            "trend": "bullish" if safe_value('SMA_20', close_price) > safe_value('SMA_50', close_price) else "bearish",
            "rsi": round(safe_value('RSI_14', 50), 2),
            "macd_signal": "buy" if safe_value('MACD_12_26_9', 0) > safe_value('MACDs_12_26_9', 0) else "sell",
            "support": round(support, 2) if support is not None else None,
            "resistance": round(resistance, 2) if resistance is not None else None,
            "volatility": round(volatility, 2) if volatility is not None else None
        }

        return summary

    except (ValueError, RuntimeError) as e:
        return {"error": str(e)}
