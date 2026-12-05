# ai-sentiment-analyzer

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![AI](https://img.shields.io/badge/AI-NLP-blueviolet?style=for-the-badge)

An AI sentiment analyzer that detects whether text is **positive, negative or neutral**, with a score and confidence percentage.

## Features

- Scored sentiment lexicon with **negation handling** ("not good" is understood correctly)
- Confidence percentage for every prediction
- Hook to plug in a real ML model / AI API (`AI_API_KEY`)
- Works offline, no extra packages needed

## How to run

Requires Python 3.10 or newer.

```
git clone https://github.com/shabdvyas/ai-sentiment-analyzer.git
cd ai-sentiment-analyzer
python sentiment.py "I love this amazing product!"
```

Or run without arguments for interactive mode.

## Example

```
Text: I love this amazing product!
Sentiment: Positive (score 6, confidence 100%)

Text: This is terrible and boring
Sentiment: Negative (score -5, confidence 100%)
```

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
