
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


class NLPEngine:

    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()

        # Download required NLP resources if missing
        resources = [
            ("corpora/stopwords", "stopwords"),
            ("corpora/wordnet", "wordnet"),
            ("tokenizers/punkt", "punkt")
        ]

        for path, package in resources:
            try:
                nltk.data.find(path)
            except LookupError:
                nltk.download(package, quiet=True)

        self.stop_words = set(stopwords.words("english"))

    def preprocess(self, text):
        """Clean and prepare employee messages."""

        # Convert text to lowercase
        text = text.lower()

        # Remove numbers and special characters
        text = re.sub(r"[^a-zA-Z\s]", "", text)

        # Tokenize the text
        tokens = nltk.word_tokenize(text)

        # Remove stopwords and lemmatize
        processed_tokens = [
            self.lemmatizer.lemmatize(word)
            for word in tokens
            if (word not in self.stop_words and len(word) > 2)
            or word in {"hi"}
        ]

        return processed_tokens


# Test the NLP engine
if __name__ == "__main__":

    nlp = NLPEngine()

    message = "hi"

    result = nlp.preprocess(message)

    print("Original message:", message)
    print("Processed words:", result)
