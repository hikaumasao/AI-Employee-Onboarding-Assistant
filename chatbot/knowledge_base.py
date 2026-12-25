
import json
from pathlib import Path


class KnowledgeBase:

    def __init__(self):

        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "knowledge_base.json"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            self.data = json.load(file)

    def get_company_info(self):
        return self.data["company_info"]

    def get_faqs(self):
        return self.data["faq"]

    def search_faq(self, query):
        query = query.lower()

        for faq in self.data["faq"]:
            for keyword in faq["keywords"]:
                if keyword.lower() in query:
                    return faq["answer"]

        return None

    def get_policy(self, policy_name):

        return self.data["policies"].get(
            policy_name.lower(),
            "Policy information is currently unavailable."
        )


if __name__ == "__main__":

    kb = KnowledgeBase()

    print("Company:", kb.get_company_info()["name"])

    question = "What are the working hours?"

    print("Question:", question)
    print("Answer:", kb.search_faq(question))
