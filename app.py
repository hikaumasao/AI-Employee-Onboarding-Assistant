
from urllib import response

from chatbot import sentiment
from chatbot.nlp_engine import NLPEngine
from chatbot.intent_classifier import IntentClassifier
from chatbot.response_generator import ResponseGenerator
from chatbot.knowledge_base import KnowledgeBase
from chatbot.checklist_manager import ChecklistManager
from chatbot.schedule_manager import ScheduleManager
from chatbot.sentiment import SentimentAnalyzer
from chatbot.employee_manager import EmployeeManager
from chatbot.employee_checklist_manager import EmployeeChecklistManager

class OnboardingAssistant:

    def __init__(self):
        self.nlp = NLPEngine()
        self.classifier = IntentClassifier()
        self.responder = ResponseGenerator()
        self.knowledge_base = KnowledgeBase()
        self.checklist = ChecklistManager()
        self.schedule = ScheduleManager()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.employee_manager = EmployeeManager()
        self.employee_checklist = EmployeeChecklistManager()
        self.current_employee_id = "EMP001"

    def chat(self, message):

        # Switch employee profile
        if message.upper().startswith("LOGIN "):
            employee_id = message.upper().replace("LOGIN ", "").strip()

            employee = self.employee_manager.get_employee(employee_id)

            if employee:
                self.current_employee_id = employee_id
                return "login", (
                    f"Welcome back, {employee['name']}! "
                    f"You are working as {employee['role']} "
                    f"in the {employee['department']} department. "
                    f"Let's continue your onboarding journey!"
                )

            return "login", "Invalid employee ID. Please try again."


        # Employee login and switching
        if message.upper().startswith("LOGIN "):

            employee_id = message.upper().replace(
                "LOGIN ", ""
            ).strip()

            employee = self.employee_manager.get_employee(
                employee_id
            )

            if employee:
                self.current_employee_id = employee_id

                return "login", (
                    f"Welcome back, {employee['name']}! "
                    f"You are working as {employee['role']} "
                    f"in the {employee['department']} department. "
                    f"Let's continue your onboarding journey!"
                )

            return "login", (
                "Invalid employee ID. Please try again."
            )


        processed_words = self.nlp.preprocess(message)
        intent = self.classifier.classify(processed_words)


        # Complete an employee onboarding task
        if message.lower().startswith("complete task"):

            try:
                task_id = int(message.split()[-1])

                success = self.employee_checklist.complete_task(
                    self.current_employee_id,
                    task_id
                )

                if success:
                    return "task", (
                        f"Task {task_id} completed successfully!"
                    )

                return "task", "Invalid task ID."

            except ValueError:
                return "task", (
                    "Please enter a valid task number. "
                    "Example: Complete task 2"
                )


        # Check first-week schedule
        if "schedule" in processed_words or "calendar" in processed_words:
            schedule = self.schedule.get_schedule()

            schedule_text = "\n".join(
                f"{item['day']}: {item['activity']} "
                f"({item['time']})"
                for item in schedule
            )

            return intent, (
                "Here is your first-week onboarding schedule:\n"
                + schedule_text
            )

        # Check employee profile requests
        words = message.upper().split()

        for word in words:
            if word.startswith("EMP") and word[3:].isdigit():
                employee = self.employee_manager.get_employee(word)

                if employee:
                    return intent, (
                        f"Employee Profile:\n"
                        f"Name: {employee['name']}\n"
                        f"Department: {employee['department']}\n"
                        f"Role: {employee['role']}\n"
                        f"Joining Date: {employee['joining_date']}\n"
                        f"Email: {employee['email']}"
                    )

                return intent, "Sorry, I couldn't find that employee ID."
        
        
        # Check employee-specific pending tasks
        if "pending" in processed_words:
            tasks = self.employee_checklist.get_tasks(
                self.current_employee_id
            )

            pending_tasks = [
                task["task"]
                for task in tasks
                if not task["completed"]
            ]

            if pending_tasks:
                task_list = "\n".join(
                    f"- {task}" for task in pending_tasks
                )

                return intent, (
                    "Your pending tasks are:\n" + task_list
                )

            return intent, "Congratulations! All tasks are completed."


        # Check employee-specific onboarding progress
        if intent == "progress":
            progress = self.employee_checklist.get_progress(
                self.current_employee_id
            )

            employee = self.employee_manager.get_employee(
                self.current_employee_id
            )

            return intent, (
                f"Hi {employee['name']}! "
                f"Your onboarding progress is "
                f"{progress['percentage']}%. "
                f"{progress['completed']} out of "
                f"{progress['total']} tasks completed. "
                f"{progress['pending']} tasks remaining."
            )

        # Search FAQ
        faq_answer = self.knowledge_base.search_faq(message)

        if faq_answer:
            return intent, faq_answer

        # Generate general response
        response = self.responder.generate_response(intent)

        # Analyse employee sentiment
        sentiment = self.sentiment_analyzer.analyze_sentiment(message)

        if sentiment == "Negative":
            response += (
                "\n\nI understand you may be facing some difficulties. "
                "Don't worry! I'm here to help. You can also contact HR "
                "for additional support."
            )

        return intent, response

if __name__ == "__main__":

    assistant = OnboardingAssistant()

    print("=" * 45)
    print("AI EMPLOYEE ONBOARDING ASSISTANT")
    print("=" * 45)
    print("Type 'quit' to exit.\n")

    while True:

        user_message = input("You: ")

        if user_message.lower().strip() == "quit":
            print("Assistant: Goodbye! Welcome aboard!")
            break

        intent, response = assistant.chat(user_message)

        print("Detected Intent:", intent)
        print("Assistant:", response)
        print()
