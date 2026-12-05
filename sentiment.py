"""AI Sentiment Analyzer — by Shabd Vyas.

Analyzes the sentiment (positive / negative / neutral) of any text using a
scored word lexicon with negation handling. Includes a hook to plug in a
real ML model or AI API later.

Usage:
    python sentiment.py "I love this amazing product!"
    python sentiment.py            # interactive mode
"""

import os
import re
import sys

POSITIVE = {
    "love": 3, "amazing": 3, "excellent": 3, "awesome": 3, "great": 2,
    "good": 2, "best": 3, "happy": 2, "brilliant": 3, "fantastic": 3,
    "wonderful": 3, "perfect": 3, "like": 1, "nice": 2, "beautiful": 2,
    "smart": 2, "fast": 1, "easy": 1, "helpful": 2, "impressive": 3,
    "success": 2, "win": 2, "winner": 3, "proud": 2, "superb": 3,
}

NEGATIVE = {
    "hate": -3, "terrible": -3, "awful": -3, "worst": -3, "bad": -2,
    "poor": -2, "slow": -1, "boring": -2, "ugly": -2, "stupid": -3,
    "fail": -2, "failure": -2, "sad": -2, "angry": -2, "broken": -2,
    "useless": -3, "disappointing": -3, "horrible": -3, "weak": -1,
    "problem": -1, "error": -1, "wrong": -1, "difficult": -1,
}

NEGATIONS = {"not", "no", "never", "don't", "dont", "isn't", "isnt", "can't", "cant"}


def get_ai_sentiment(text):
    """Hook: return sentiment from a real AI API, or None to use the lexicon.

    Set AI_API_KEY and implement your provider call here.
    """
    if not os.environ.get("AI_API_KEY"):
        return None
    return None


def analyze(text):
    """Return (label, score, confidence%) for the given text."""
    ai_result = get_ai_sentiment(text)
    if ai_result:
        return ai_result

    words = re.findall(r"[a-z']+", text.lower())
    score = 0
    negate = False
    for word in words:
        if word in NEGATIONS:
            negate = True
            continue
        value = POSITIVE.get(word, 0) + NEGATIVE.get(word, 0)
        if value:
            score += -value if negate else value
        negate = False

    if score > 0:
        label = "Positive"
    elif score < 0:
        label = "Negative"
    else:
        label = "Neutral"
    confidence = min(100, abs(score) * 20) if score else 50
    return label, score, confidence


def main():
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
        label, score, confidence = analyze(text)
        print(f"Text: {text}")
        print(f"Sentiment: {label} (score {score}, confidence {confidence}%)")
        return

    print("AI Sentiment Analyzer — type a sentence, 'quit' to exit.")
    while True:
        try:
            text = input("Text: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if text.lower() in ("quit", "exit"):
            break
        if text:
            label, score, confidence = analyze(text)
            print(f"Sentiment: {label} (score {score}, confidence {confidence}%)")


if __name__ == "__main__":
    main()
