
class IntentClassifier:

    def __init__(self):

        self.intents = {

            "greeting": [
                "hello", "hi", "hey", "good morning"
            ],

            "positive_feedback": [
                "excited", "happy", "glad", "enjoy", "wonderful"
            ],

            "concern": [
                "worried", "confused", "stressed", "difficult",
                "problem", "issue", "help"
            ],

            "documents": [
                "document", "paperwork", "certificate",
                "identity", "verification", "submit"
            ],

            "training": [
                "training", "course", "module", "learn"
            ],

            "schedule": [
                "schedule", "timing", "time", "calendar",
                "first day"
            ],

            "benefits": [
                "benefit", "insurance", "leave",
                "holiday", "salary"
            ],

            "it_support": [
                "laptop", "email", "password",
                "account", "access", "vpn"
            ],

            "progress": [
                "progress", "status", "completed", "pending"
            ],

            "contact": [
                "contact", "support", "hr", "manager"
            ]

        }

    def classify(self, processed_words):

        scores = {}

        for intent, keywords in self.intents.items():

            score = sum(
                1 for word in processed_words
                if word in keywords
            )

            scores[intent] = score

        best_intent = max(scores, key=scores.get)

        if scores[best_intent] == 0:
            return "unknown"

        return best_intent
if __name__ == "__main__":

    classifier = IntentClassifier()

    test_words = ["training", "module"]

    result = classifier.classify(test_words)

    print("Detected Intent:", result)