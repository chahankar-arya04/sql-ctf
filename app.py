from flask import Flask, render_template, request, redirect, url_for, session, g
import sqlite3

app = Flask(__name__)
app.secret_key = "supersecretkey"
DATABASE = "ctf.db"

# ---------- Database Connection ----------
def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()

# ---------- Routes ----------
@app.route("/")
def index():
    return render_template("index.html")

# Vulnerable Login (for SQLi challenge)
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # ⚠️ Intentionally vulnerable query (for challenge)
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        cur = get_db().cursor()
        cur.execute(query)
        user = cur.fetchone()

        if user:
            session["username"] = user[1]  # assuming column 1 = username
            return redirect(url_for("dashboard"))
        else:
            error = "❌ Invalid credentials!"
    return render_template("index.html", error=error)

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html", username=session["username"])

@app.route("/submit", methods=["GET", "POST"])
def submit():
    if "username" not in session:
        return redirect(url_for("login"))

    message = None
    if request.method == "POST":
        flag_input = request.form["flag"]
        username = session["username"]

        # ✅ Example correct flag (change this for your challenge)
        correct_flag = "FLAG{SQLI_SUCCESS}"

        if flag_input == correct_flag:
            message = "✅ Correct flag! Your score has been updated."
        else:
            message = "❌ Wrong flag. Try again."

        # Store all submissions (correct or wrong) for tracking
        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO submissions (username, flag) VALUES (?, ?)",
            (username, flag_input)
        )
        db.commit()

    return render_template("submit.html", message=message)

@app.route("/leaderboard")
def leaderboard():
    db = get_db()
    cur = db.cursor()
    cur.execute(
        "SELECT username, SUM(CASE WHEN flag='FLAG{SQLI_SUCCESS}' THEN 1 ELSE 0 END) as score "
        "FROM submissions GROUP BY username ORDER BY score DESC"
    )
    rows = cur.fetchall()
    return render_template("leaderboard.html", rows=rows)

@app.route("/hints")
def hints():
    return render_template("hints.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

# ---------- Run App ----------
if __name__ == "__main__":
    app.run(debug=True)
