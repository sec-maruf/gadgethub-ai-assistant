# backend/sentiment.py
"""
Sentiment Analysis Module

Simple but effective keyword-based sentiment detector used to trigger
auto-escalation and ticket creation for frustrated customers.
"""

def analyze_sentiment(text: str) -> str:
    """
    Analyze customer message for negative sentiment.
    
    Returns:
        "negative" if frustration indicators are found
        "positive" otherwise (neutral or positive)
    
    Note: This is a lightweight rule-based approach suitable for capstone.
          Can be upgraded to a proper ML model later.
    """
    negative_keywords = [
        "ridiculous", "sucks", "terrible", "angry", "frustrated",
        "late", "bad", "horrible", "useless", "disappointed", "worst"
    ]
    
    text_lower = text.lower()
    return "negative" if any(word in text_lower for word in negative_keywords) else "positive"