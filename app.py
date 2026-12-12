from flask import Flask, request, redirect
import sqlite3

app = Flask(__name__)

SHOP_NAME = "Soham's Shop"   # constant
MAX_NAMES = 5                # constant: the guestbook holds 5 names at most

db = sqlite3.connect("shop.db", check_same_thread=False)
db.execute("CREATE TABLE IF NOT EXISTS names (name TEXT)")

# Show the page
@app.route("/")
def home():
    return open("index.html").read()

# GET: give the page all the names
@app.route("/names")
def get_names():
    rows = db.execute("SELECT name FROM names").fetchall()
    return {"shop": SHOP_NAME, "names": [row[0] for row in rows]}

# POST: save a new name
@app.route("/names", methods=["POST"])
def add_name():
    count = db.execute("SELECT COUNT(*) FROM names").fetchone()[0]
    if count >= MAX_NAMES:
        return "Guestbook is full!"
    db.execute("INSERT INTO names VALUES (?)", (request.form["name"],))
    db.commit()
    return redirect("/")

# POST: delete all names
@app.route("/clear", methods=["POST"])
def clear_names():
    db.execute("DELETE FROM names")
    db.commit()
    return redirect("/")

app.run(port=8000)
