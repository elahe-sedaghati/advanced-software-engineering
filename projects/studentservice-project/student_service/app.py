from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
@app.route('/')
def home():
    return "University Student Management System is Running!"
DATABASE = "students.db"


def get_db():
    return sqlite3.connect(DATABASE)


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            student_number TEXT UNIQUE NOT NULL,
            major TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/students", methods=["GET"])
def get_students():
    conn = get_db()
    rows = conn.execute(
        "SELECT id, name, student_number, major FROM students"
    ).fetchall()
    conn.close()

    students = [
        {
            "id": row[0],
            "name": row[1],
            "student_number": row[2],
            "major": row[3]
        }
        for row in rows
    ]

    return jsonify(students)


@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    student_number = data.get("student_number")
    major = data.get("major")

    if not all([name, student_number, major]):
        return jsonify({"error": "All fields are required"}), 400

    conn = get_db()

    try:
        conn.execute(
            "INSERT INTO students (name, student_number, major) VALUES (?, ?, ?)",
            (name, student_number, major)
        )
        conn.commit()

        return jsonify({
            "message": "Student added successfully"
        }), 201

    except sqlite3.IntegrityError:
        return jsonify({"error": "Student number already exists"}), 409

    finally:
        conn.close()

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    student_number = data.get("student_number")
    major = data.get("major")

    if not all([name, student_number, major]):
        return jsonify({"error": "All fields are required"}), 400

    conn = get_db()

    try:
        cursor = conn.execute(
            """
            UPDATE students
            SET name = ?, student_number = ?, major = ?
            WHERE id = ?
            """,
            (name, student_number, major, student_id)
        )
        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        return jsonify({"message": "Student updated successfully"}), 200

    except sqlite3.IntegrityError:
        return jsonify({"error": "Student number already exists"}), 409

    finally:
        conn.close()
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    student_number = data.get("student_number")
    major = data.get("major")

    if not all([name, student_number, major]):
        return jsonify({"error": "All fields are required"}), 400

    conn = get_db()

    try:
        cursor = conn.execute(
            """
            UPDATE students
            SET name = ?, student_number = ?, major = ?
            WHERE id = ?
            """,
            (name, student_number, major, student_id)
        )

        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        return jsonify({
            "message": "Student updated successfully"
        }), 200

    except sqlite3.IntegrityError:
        return jsonify({"error": "Student number already exists"}), 409

    finally:
        conn.close()
if __name__ == "__main__":
    init_db()
    app.run(port=5001, debug=True)