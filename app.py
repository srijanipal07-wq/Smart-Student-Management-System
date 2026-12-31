
from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB = Path(__file__).with_name("students.db")


def connect_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                roll TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL,
                marks REAL NOT NULL CHECK(marks BETWEEN 0 AND 100),
                grade TEXT NOT NULL
            )
        """)


def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    return "F"


@app.route("/")
def home():
    with connect_db() as conn:
        students = conn.execute(
            "SELECT * FROM students ORDER BY id DESC"
        ).fetchall()

    total = len(students)
    passed = sum(s["marks"] >= 40 for s in students)
    failed = total - passed

    average = round(
        sum(s["marks"] for s in students) / total, 2
    ) if total else 0

    return render_template(
        "index.html",
        students=students,
        total=total,
        passed=passed,
        failed=failed,
        average=average
    )


@app.route("/save", methods=["POST"])
def save_student():

    name = request.form.get("name", "").strip()
    roll = request.form.get("roll", "").strip()
    course = request.form.get("course", "").strip()
    student_id = request.form.get("id", "").strip()
    marks_input = request.form.get("marks", "").strip()

    if not name:
        return "Student Name is missing. Check index.html.", 400

    if not roll:
        return "Roll Number is missing.", 400

    if not course:
        return "Course is missing.", 400

    try:
        marks = float(marks_input)
    except ValueError:
        return "Please enter valid marks.", 400

    if not 0 <= marks <= 100:
        return "Marks must be between 0 and 100.", 400

    grade = calculate_grade(marks)

    try:
        with connect_db() as conn:

            if student_id:
                conn.execute("""
                    UPDATE students
                    SET name=?, roll=?, course=?, marks=?, grade=?
                    WHERE id=?
                """, (
                    name, roll, course,
                    marks, grade, student_id
                ))

            else:
                conn.execute("""
                    INSERT INTO students
                    (name, roll, course, marks, grade)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    name, roll, course, marks, grade
                ))

    except sqlite3.IntegrityError:
        return "Roll number already exists. Go back and try again.", 400

    return redirect(url_for("home"))


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    with connect_db() as conn:
        conn.execute(
            "DELETE FROM students WHERE id=?",
            (student_id,)
        )

    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run()
