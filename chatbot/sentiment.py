
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


class SentimentAnalyzer:

    def __init__(self):
        self.analyzer = SentimentIntensityAnalyzer()

    def analyze_sentiment(self, message):

        scores = self.analyzer.polarity_scores(message)

        compound_score = scores["compound"]

        if compound_score >= 0.05:
            sentiment = "Positive"

        elif compound_score <= -0.05:
            sentiment = "Negative"

        else:
            sentiment = "Neutral"

        return sentiment


if __name__ == "__main__":

    analyzer = SentimentAnalyzer()

    messages = [
        "I'm excited to join the company!",
        "I feel confused and worried.",
        "I have a question about my training."
    ]

    for message in messages:
        result = analyzer.analyze_sentiment(message)

        print("Message:", message)
        print("Sentiment:", result)
        print("-" * 35)
