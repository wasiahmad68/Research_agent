from tools.news_fetcher import get_news
from tools.sentiment_model import analyze_sentiment

def run_sentiment_analysis(ticker: str) -> dict:
    """Runs the sentiment analysis for a given stock ticker."""
    try:
        news_articles = get_news(ticker)

        if not news_articles:
            return {"news_sentiment": "neutral", "score": 0.0, "top_topics": []}

        sentiments = []
        for article in news_articles:
            sentiment = analyze_sentiment(article['headline'])
            sentiments.append(sentiment['score'] if sentiment['label'] == 'positive' else -sentiment['score'] if sentiment['label'] == 'negative' else 0)

        aggregated_score = sum(sentiments) / len(sentiments)

        if aggregated_score > 0.2:
            sentiment_label = "positive"
        elif aggregated_score < -0.2:
            sentiment_label = "negative"
        else:
            sentiment_label = "neutral"

        # Extract topics for display (limit to 20 for UI)
        top_topics = []
        for article in news_articles[:20]:
            top_topics.append({
                "headline": article['headline'],
                "link": article.get('link', '')
            })

        return {
            "news_sentiment": sentiment_label,
            "score": round(aggregated_score, 2),
            "total_analyzed": len(news_articles),
            "top_topics": top_topics
        }

    except (ValueError, RuntimeError) as e:
        return {"error": str(e)}
