
from flask import Flask, render_template, request, redirect, url_for, session, jsonify

from chatbot.employee_manager import EmployeeManager
from chatbot.employee_checklist_manager import EmployeeChecklistManager
from chatbot.schedule_manager import ScheduleManager
from app import OnboardingAssistant


app = Flask(__name__)

# Demo secret key. Replace before production use.
app.secret_key = "technova_demo_secret_key"

# Initialise project managers
employee_manager = EmployeeManager()
checklist_manager = EmployeeChecklistManager()
schedule_manager = ScheduleManager()
assistant = OnboardingAssistant()


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():

    employee_id = request.form.get("employee_id", "").strip().upper()

    employee = employee_manager.get_employee(employee_id)

    if employee:
        session["employee_id"] = employee_id
        return redirect(url_for("dashboard"))

    return render_template(
        "login.html",
        error="Invalid employee ID. Please try again."
    )


@app.route("/dashboard")
def dashboard():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    employee_id = session["employee_id"]

    employee = employee_manager.get_employee(employee_id)
    progress = checklist_manager.get_progress(employee_id)
    tasks = checklist_manager.get_tasks(employee_id)
    schedule = schedule_manager.get_schedule()

    return render_template(
        "dashboard.html",
        employee=employee,
        progress=progress,
        tasks=tasks,
        schedule=schedule
    )


@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))



@app.route("/chat")
def chat_page():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    employee = employee_manager.get_employee(
        session["employee_id"]
    )

    return render_template(
        "chatbot.html",
        employee=employee
    )


@app.route("/chat/message", methods=["POST"])
def chat_message():

    if "employee_id" not in session:
        return jsonify({"error": "Please log in first."}), 401

    data = request.get_json()
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Please enter a message."}), 400

    # Use the currently logged-in employee
    assistant.current_employee_id = session["employee_id"]

    intent, response = assistant.chat(message)

    return jsonify({
        "intent": intent,
        "response": response
    })


if __name__ == "__main__":
    app.run(debug=True)
