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

Login Page:

Users must log in with username and password.

The login page is intentionally vulnerable to SQL Injection.

Dashboard:

After login, users reach the dashboard where they can submit flags.

Flag Submission:

Submit the correct flag:

FLAG{SQLI_SUCCESS}


Correct submission updates your score.

Leaderboard:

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
