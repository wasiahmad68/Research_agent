import streamlit as st
import sys
import os
import pandas as pd

# Add the parent directory to the path to import modules from other directories
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.technical_agent import run_technical_analysis
from agents.fundamental_agent import run_fundamental_analysis
from agents.sentiment_agent import run_sentiment_analysis

st.title("AI Stock Research Agent")

ticker = st.text_input("Enter a stock ticker (e.g., AAPL):")

if st.button("Analyze"):
    if ticker:
        st.write(f"Analyzing {ticker}...")
        
        # Run technical analysis
        st.subheader("Technical Analysis")
        technical_data = run_technical_analysis(ticker)
        if "error" in technical_data:
            st.error(technical_data["error"])
        else:
            st.table(pd.DataFrame([technical_data]))
            
            # Comparison Logic for Technical
            rsi = technical_data.get('rsi', 50)
            if rsi < 30:
                tech_signal = "🟢 **Oversold (Buy Signal)**: The stock is potentially undervalued."
            elif rsi > 70:
                tech_signal = "🔴 **Overbought (Sell Signal)**: The stock might be due for a correction."
            else:
                tech_signal = "🟡 **Neutral**: RSI is in the middle range."
            
            st.info(f"**Current Signal:** {tech_signal}")
            
            with st.expander("Technical Reference Guide"):
                st.write("**RSI:** Below 30 is generally considered oversold (buying opportunity), above 70 is overbought (selling opportunity).")
                st.write("**MACD:** A 'buy' signal occurs when the MACD line crosses above the signal line.")
                st.write("**Trend:** Bullish indicates short-term average is above long-term average.")

        # Run fundamental analysis
        st.subheader("Fundamental Analysis")
        fundamental_data = run_fundamental_analysis(ticker)
        if "error" in fundamental_data:
            st.error(fundamental_data["error"])
        else:
            # Format values to show both decimal and percentage for display
            display_data = fundamental_data.copy()
            if 'roe' in display_data and display_data['roe'] is not None:
                val = display_data['roe']
                display_data['roe'] = f"{val:.2f} ({val * 100:.2f}%)"
            if 'revenue_growth' in display_data and display_data['revenue_growth'] is not None:
                val = display_data['revenue_growth']
                display_data['revenue_growth'] = f"{val:.2f} ({val * 100:.2f}%)"
            if 'pe_ratio' in display_data and display_data['pe_ratio'] is not None:
                display_data['pe_ratio'] = f"{display_data['pe_ratio']:.2f}"
            if 'debt_to_equity' in display_data and display_data['debt_to_equity'] is not None:
                display_data['debt_to_equity'] = f"{display_data['debt_to_equity']:.2f}"
            
            st.table(pd.DataFrame([display_data]))
            
            # Comparison Logic for Fundamental
            score = fundamental_data.get('fundamental_score', 0)
            if score >= 0.7:
                fund_signal = "🟢 **Strong Fundamentals**: High score indicates a healthy company."
            elif score >= 0.4:
                fund_signal = "🟡 **Average Fundamentals**: Some metrics are strong, others are weak."
            else:
                fund_signal = "🔴 **Weak Fundamentals**: Low score suggests financial caution."
            
            st.info(f"**Current Signal:** {fund_signal}")

            with st.expander("Fundamental Reference Guide"):
                st.write("**P/E Ratio:** Generally, < 20-25 is considered good value, but varies by industry.")
                st.write("**ROE:** > 15% is typically considered strong management performance.")
                st.write("**Debt to Equity:** < 50% is generally considered low risk.")
                st.write("**Revenue Growth:** > 10% is considered healthy growth.")

        # Run sentiment analysis
        st.subheader("Sentiment Analysis")
        with st.spinner("Analyzing sentiment..."):
            sentiment_data = run_sentiment_analysis(ticker)
        if "error" in sentiment_data:
            st.error(sentiment_data["error"])
        else:
            # Comparison Logic for Sentiment
            sent_label = sentiment_data.get('news_sentiment', 'neutral').lower()
            if sent_label == 'positive':
                sent_signal = "🟢 **Positive Sentiment**: News coverage is currently optimistic."
            elif sent_label == 'negative':
                sent_signal = "🔴 **Negative Sentiment**: News coverage is currently pessimistic."
            else:
                sent_signal = "🟡 **Neutral Sentiment**: No clear direction in recent news."
            
            st.info(f"**Current Signal:** {sent_signal}")
            total = sentiment_data.get('total_analyzed', 0)
            st.write(f"**Score:** {sentiment_data['score']} (Analyzed {total} articles)")
            
            with st.expander("Sentiment Reference Guide"):
                st.write("**Score Range:** -1.0 (Extremely Negative) to +1.0 (Extremely Positive).")
                st.write("**Neutral Zone:** -0.2 to +0.2 is typically considered neutral market noise.")
            
            st.write("**Top 20 Headlines:**")
            for topic in sentiment_data['top_topics']:
                if isinstance(topic, dict):
                    headline = topic.get('headline', 'No Headline')
                    link = topic.get('link', '')
                    if link:
                        st.markdown(f"- [{headline}]({link})")
                    else:
                        st.write(f"- {headline}")
                else:
                    st.write(f"- {topic}")
