SQL Injection CTF Challenge
Objective

This is a beginner-friendly web-based CTF challenge designed to teach and test SQL Injection (SQLi) vulnerabilities. Users will exploit the login page to access the dashboard and submit flags. The system includes a scoring mechanism and a leaderboard.

Setup Instructions

Clone the repository:

git clone https://github.com/chahankar-arya04/sql-ctf.git
cd sql-ctf


Set up a virtual environment (optional but recommended):

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows


Install dependencies:

pip install -r requirements.txt


Initialize the database:

python
>>> from app import db, create_app
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
...
>>> exit()


Run the Flask server:

python run.py


Access the app:
Open a browser and go to http://127.0.0.1:5000

Task / Challenge
Login Page

Users must log in with username and password.

The login page is intentionally vulnerable to SQL Injection.

Dashboard

After login, users reach the dashboard where they can submit flags.

Flag Submission

Submit the correct flag:

FLAG{SQLI_SUCCESS}


Correct submission updates your score.

Leaderboard

Displays users ranked by score.

Optional Enhancements

Add multiple flags for progressive difficulty: FLAG{SQLI_1}, FLAG{SQLI_2}, etc.

Implement hints for users.

Dockerize the challenge for easy deployment.

Security Note

The SQL Injection vulnerability is intentional for CTF purposes.

Do not deploy this code in production without securing the input fields.

Project Structure
sql-ctf/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── models.py
│   ├── templates/
│   └── static/
├── ctf.db
├── requirements.txt
├── run.py
└── README.md

Hints (Beginner-Friendly)

SQL Injection Basics

The login form is intentionally vulnerable.

Think about how SQL queries work in the backend:

SELECT * FROM users WHERE username='…' AND password='…'


Try to manipulate the query using special characters like ' or --.

Testing Input

Start with simple payloads to see if the login behaves differently.

For example, entering a single quote ' may cause an error or unexpected behavior.

Bypassing Authentication

Consider ways to log in without knowing the password.

Look for ways to inject logic into the SQL query so it always returns true.

Flag Submission

Once you reach the dashboard, you will be asked to submit a flag.

Pay attention to hints in the challenge text or HTML elements.

Leaderboard

Correctly submitted flags will increase your score and appear on the leaderboard.

💡 Tip: Think like the backend database — if you can control the SQL query, you can manipulate the login. Start simple, test, and iterate.
