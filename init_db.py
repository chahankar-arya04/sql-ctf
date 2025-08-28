import sqlite3

connection = sqlite3.connect('ctf.db')

with open('schema.sql') as f:
    connection.executescript(f.read())

cur = connection.cursor()

# Insert or update default user
cur.execute("INSERT OR REPLACE INTO users (username, password) VALUES (?, ?)", ("admin", "admin123"))

# Insert or update a challenge flag
cur.execute("INSERT OR REPLACE INTO flags (challenge, flag) VALUES (?, ?)", 
            ("sqli_challenge", "FLAG{SQLi_login_bypass_success}"))

# Insert or update a leaderboard entry
cur.execute("INSERT OR REPLACE INTO leaderboard (username, score) VALUES (?, ?)", ("admin", 100))

connection.commit()
connection.close()
