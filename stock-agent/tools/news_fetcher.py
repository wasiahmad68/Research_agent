import finnhub
import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

def get_moneycontrol_news(ticker: str) -> list:
    """Scrapes news from MoneyControl for Indian stocks and converts to markdown-style list."""
    try:
        search_term = ticker.split('.')[0]
        url = f"https://www.moneycontrol.com/news/tags/{search_term.lower()}.html"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code != 200:
            url = f"https://www.moneycontrol.com/news/stock-news/{search_term.lower()}.html"
            response = requests.get(url, headers=headers, timeout=15)
            if response.status_code != 200:
                return []
            
        soup = BeautifulSoup(response.text, 'html.parser')
        articles = []
        
        # MoneyControl news list items
        news_items = soup.select('li.clearfix h2 a')
        if not news_items:
            news_items = soup.select('.news_class h2 a')
        
        for item in news_items[:20]:
            headline = item.get_text().strip()
            link = item.get('href', '')
            if headline:
                articles.append({
                    'headline': headline,
                    'link': link,
                    'source': 'MoneyControl'
                })
        
        return articles
    except Exception as e:
        print(f"MoneyControl scrape error: {e}")
        return []

def get_news(ticker: str) -> list:
    """Fetches news articles for a given stock ticker."""
    # Check if it's an Indian stock
    is_indian = ".NS" in ticker.upper() or ".BO" in ticker.upper()
    
    if is_indian:
        mc_news = get_moneycontrol_news(ticker)
        if mc_news:
            return mc_news

    api_key = os.getenv("FINNHUB_API_KEY")
    if not api_key:
        raise ValueError("Finnhub API key not found. Please set the FINNHUB_API_KEY environment variable.")

    finnhub_client = finnhub.Client(api_key=api_key)

    # Fetch news for the last 30 days
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)

    try:
        # Try fetching company-specific news
        news = finnhub_client.company_news(ticker, _from=start_date.strftime('%Y-%m-%d'), to=end_date.strftime('%Y-%m-%d'))
        return news
    except Exception as e:
        # Check if it's a 403 error (either via status_code attribute or string matching)
        if (hasattr(e, 'status_code') and e.status_code == 403) or "403" in str(e):
            # If we haven't tried MoneyControl yet (e.g. it wasn't detected as Indian but failed with 403)
            mc_news = get_moneycontrol_news(ticker)
            if mc_news:
                return mc_news
                
            try:
                # Fallback: Fetch general business news
                gen_news = finnhub_client.general_news('business', min_id=0)
                # Extract the main name (e.g., 'RELIANCE' from 'RELIANCE.NS')
                clean_ticker = ticker.split('.')[0].upper()
                # Filter headlines that mention the company
                filtered = [n for n in gen_news if clean_ticker in n['headline'].upper()]
                return filtered[:20]
            except Exception:
                return []
        # For other errors, re-raise
        return [] # Return empty list instead of crashing the whole app flow
    except Exception as e:
        raise RuntimeError(f"Failed to fetch news for {ticker}: {e}")
