# BugBuddy — Beginner Coding Error Explainer

BugBuddy is a student-friendly Flask web app that explains common programming errors and provides a debugging checklist. It includes a responsive frontend, a Python backend, and SQLite history.

## Features
- Error message input and language selection (Python, C, Java, JavaScript, Other)
- Rule-based explanations for common beginner errors
- General debugging checklist for unknown errors
- Saved explanation history (SQLite)
- Delete history entries
- Simple health endpoint at `/health`

> This starter version uses a small local rule set, not a live AI model. You can add an AI API later if your project requires generated explanations.

## Run locally

### 1. Install Python
Use Python 3.10 or newer.

### 2. Create and activate a virtual environment
Windows PowerShell:
```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
```
Windows CMD:
```bat
python -m venv .venv
.venv\\Scripts\\activate.bat
```
macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Start the app
```bash
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Project structure
```text
BugBuddy/
├── app.py
├── requirements.txt
├── README.md
├── bugbuddy.db          # created automatically on first run
├── templates/
│   ├── base.html
│   ├── index.html
│   └── history.html
└── static/
    ├── css/style.css
    └── js/app.js
```

## Add more error rules
Open `RULES` in `app.py` and add a dictionary with:
- `language`: language key
- `keywords`: phrases to match in the error
- `title`: heading shown in the result
- `meaning`: beginner-friendly explanation
- `checks`: list of debugging steps

## Important
`debug=True` is suitable only for local development. Do not deploy the app publicly with the development server or default secret key.
