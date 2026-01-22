import os
from nltk.sentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()
def sentiment_analysis(introspect):
    files = os.listdir("diary")
    files = sorted(files)
    sentiment = {}
    for file in files:
        with open(f"diary/{file}", encoding="utf-8") as f:
            content = f.read()
            scores = analyzer.polarity_scores(content)
            date = file.strip('.txt')
            if introspect == "positive":
                sentiment[date] = scores["pos"]
            else:
                sentiment[date] = scores["neg"]
    return sentiment

if __name__ == "__main__":
    print(sentiment_analysis('positive'))