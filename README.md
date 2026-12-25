
# AI Employee Onboarding Assistant

## Project Overview

The AI Employee Onboarding Assistant is a web-based application designed to simplify and improve the employee onboarding process.

It helps employees access onboarding information, check their assigned tasks, view their first-week schedule, and track their onboarding progress through an interactive chatbot and dashboard.

## Features

- **AI Chatbot:** Answers employee questions using intent classification and a predefined knowledge base.
- **NLP Processing:** Processes employee messages using NLTK.
- **Employee Login:** Supports separate demo employee accounts.
- **Personalised Dashboard:** Displays employee details and onboarding progress.
- **Document Checklist:** Tracks required employee documents.
- **Task Management:** Allows employees to complete onboarding tasks through the chatbot.
- **Progress Tracking:** Automatically updates completed and pending tasks.
- **First-Week Schedule:** Displays the employee onboarding schedule.
- **Sentiment Analysis:** Detects positive, negative and neutral employee messages.
- **FAQ System:** Provides answers to common onboarding questions.
- **Responsive Interface:** Provides a user-friendly web interface.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- NLTK
- Pandas
- VADER Sentiment Analysis
- JSON

## Project Structure

```text
AI_ONBOARDING_EMPLOYEE/
│
├── chatbot/
├── data/
├── reports/
├── static/
│   ├── css/
│   └── js/
├── templates/
├── app.py
├── web_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd AI_ONBOARDING_EMPLOYEE
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python web_app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000/
```

## Demo Employee Accounts

| Employee ID | Employee Name | Role |
|---|---|---|
| EMP001 | Alex Johnson | AI Intern |
| EMP002 | Sarah Williams | HR Intern |

These are fictional demonstration accounts.

## Future Enhancements

- Multilingual chatbot support.
- Email notifications for onboarding tasks.
- Integration with real HR management systems.
- Secure authentication and role-based access.
- Advanced AI-powered question answering.

## Project Purpose

This project demonstrates how automation, natural language processing and web technologies can improve the employee onboarding experience.

---

**Note:** This is an academic demonstration project. Employee information and company policies are fictional sample data.


## Project Demo

Watch the AI Employee Onboarding Assistant demo: https://youtu.be/HFS8dCzYZX8
