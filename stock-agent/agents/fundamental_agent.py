from tools.market_data import get_company_info

def run_fundamental_analysis(ticker: str) -> dict:
    """Runs the fundamental analysis for a given stock ticker."""
    try:
        info = get_company_info(ticker)

        # Define weights for scoring
        weights = {
            'returnOnEquity': 0.3,
            'trailingPE': 0.2,
            'debtToEquity': 0.2,
            'revenueGrowth': 0.3
        }

        # Simple scoring logic (can be improved)
        score = 0
        if info.get('returnOnEquity', 0) > 0.15:
            score += weights['returnOnEquity']
        if 0 < info.get('trailingPE', 100) < 25:
            score += weights['trailingPE']
        if info.get('debtToEquity', 100) < 50:
            score += weights['debtToEquity']
        if info.get('revenueGrowth', 0) > 0.1:
            score += weights['revenueGrowth']

        summary = {
            "pe_ratio": info.get('trailingPE'),
            "roe": info.get('returnOnEquity'),
            "debt_to_equity": info.get('debtToEquity'),
            "revenue_growth": info.get('revenueGrowth'),
            "fundamental_score": round(score, 2)
        }

        return summary

    except (ValueError, RuntimeError) as e:
        return {"error": str(e)}
