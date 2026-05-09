import pandas as pd
import ta

def calculate_technical_indicators(price_data: pd.DataFrame) -> pd.DataFrame:
    """Calculates a set of technical indicators for the given price data."""
    if price_data.empty:
        raise ValueError("Price data is empty.")

    # Calculate indicators using the 'ta' library
    price_data['RSI_14'] = ta.momentum.rsi(price_data['Close'], window=14)
    
    macd = ta.trend.MACD(price_data['Close'])
    price_data['MACD_12_26_9'] = macd.macd()
    price_data['MACDh_12_26_9'] = macd.macd_diff()
    price_data['MACDs_12_26_9'] = macd.macd_signal()
    
    price_data['SMA_20'] = ta.trend.sma_indicator(price_data['Close'], window=20)
    price_data['SMA_50'] = ta.trend.sma_indicator(price_data['Close'], window=50)
    
    bb = ta.volatility.BollingerBands(price_data['Close'], window=20, window_dev=2)
    price_data['BBL_20_2.0'] = bb.bollinger_lband()
    price_data['BBM_20_2.0'] = bb.bollinger_mavg()
    price_data['BBU_20_2.0'] = bb.bollinger_hband()
    
    price_data['ATR_14'] = ta.volatility.average_true_range(price_data['High'], price_data['Low'], price_data['Close'], window=14)
    price_data['ATRr_14'] = price_data['ATR_14'] / price_data['Close'] * 100

    # Some indicators might produce NaN values for the initial periods
    price_data.dropna(inplace=True)

    return price_data
