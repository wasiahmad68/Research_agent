from transformers import BertTokenizer, BertForSequenceClassification
import torch

# Load FinBERT model and tokenizer
model_name = "yiyanghkust/finbert-tone"
tokenizer = BertTokenizer.from_pretrained(model_name)
model = BertForSequenceClassification.from_pretrained(model_name)

def analyze_sentiment(text: str) -> dict:
    """Analyzes the sentiment of a given text using FinBERT."""
    if not text:
        return {"label": "neutral", "score": 0.0}

    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)

    scores = torch.nn.functional.softmax(outputs.logits, dim=-1)
    # The model returns scores for positive, negative, neutral
    positive_score = scores[0][0].item()
    negative_score = scores[0][1].item()
    neutral_score = scores[0][2].item()

    # Determine the label with the highest score
    if positive_score > negative_score and positive_score > neutral_score:
        label = "positive"
        score = positive_score
    elif negative_score > positive_score and negative_score > neutral_score:
        label = "negative"
        score = negative_score
    else:
        label = "neutral"
        score = neutral_score

    return {"label": label, "score": score}
