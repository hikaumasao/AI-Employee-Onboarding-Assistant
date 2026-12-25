
import random


class ResponseGenerator:

    def __init__(self):

        self.responses = {

            "greeting": [
                "Hello! Welcome aboard! How can I help you today?",
                "Hi there! I'm your onboarding assistant. What would you like to know?",
                "Hey! Great to see you. How can I assist you?",
                "Good to have you here! What can I help you with?",
                "Welcome to the team! Feel free to ask me anything about onboarding.",
                "Hey there! Ready to begin your onboarding journey?"
            ],

            "positive_feedback": [
                "That's wonderful! We're excited to have you on board!",
                "Welcome to the team! Wishing you a great journey with us!"
            ],

            "concern": [
                "I'm sorry you're facing difficulties. I'm here to help.",
                "Don't worry! Let's work through your concern together."
            ],

            "documents": [
                "You need to submit your identity proof, educational certificates, bank details and passport-size photograph.",
                "Your document checklist includes identity proof, educational certificates and joining forms."
            ],

            "training": [
                "Your training includes company orientation, code of conduct, tools and technologies, and project overview.",
                "You can begin with company orientation, followed by technical and compliance training."
            ],

            "schedule": [
                "Your first week includes orientation, documentation, team introduction, training and project kickoff."
            ],

            "benefits": [
                "Employee benefits may include health insurance, paid leave and professional development. Please check your official HR policy."
            ],

            "it_support": [
                "For IT setup, collect your laptop, configure your company email and request access to required tools."
            ],

            "progress": [
                "Let's check your onboarding progress! You can view your completed and pending tasks on the dashboard."
            ],

            "contact": [
                "For assistance, please contact your HR department or IT support team."
            ]

        }

    def generate_response(self, intent):

        if intent in self.responses:

            return random.choice(self.responses[intent])

        return (
            "I'm sorry, I couldn't understand your question. "
            "But I'm here to help you with your onboarding!\n\n"
            "You can ask me about:\n"
            "1. Document submission\n"
            "2. Training modules\n"
            "3. First-week schedule\n"
            "4. Employee benefits\n"
            "5. Onboarding progress\n"
            "6. IT support\n\n"
            "Please try asking me one of these questions!"
        )


# Test response generator
if __name__ == "__main__":

    bot = ResponseGenerator()

    test_intent = "training"

    response = bot.generate_response(test_intent)

    print("Detected Intent:", test_intent)
    print("Chatbot:", response)
