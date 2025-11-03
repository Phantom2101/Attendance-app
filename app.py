from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create DB if not exists
conn = sqlite3.connect("attendance.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS students (name TEXT, status TEXT)")
conn.commit()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    status = request.form["status"]
    cursor.execute("INSERT INTO students VALUES (?, ?)", (name, status))
    conn.commit()
    return "Attendance Recorded!"

@app.route("/view")
def view():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    return str(data)

if __name__ == "__main__":
    app.run(debug=True)
