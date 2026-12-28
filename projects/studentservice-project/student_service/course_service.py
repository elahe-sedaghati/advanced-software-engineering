from flask import Blueprint, request, jsonify
from database import get_connection

course_bp = Blueprint("courses", __name__)


@course_bp.get("/courses")
def list_courses():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT c.*, t.name AS teacher_name
            FROM courses c
            LEFT JOIN teachers t ON c.teacher_id = t.id
            ORDER BY c.id
        """).fetchall()

    return jsonify([dict(row) for row in rows]), 200


@course_bp.get("/courses/<int:course_id>")
def get_course(course_id):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM courses WHERE id=?",
            (course_id,)
        ).fetchone()

    if row is None:
        return jsonify({"error": "درس پیدا نشد"}), 404

    return jsonify(dict(row)), 200


@course_bp.post("/courses")
def create_course():
    data = request.get_json(silent=True) or {}

    code = str(data.get("course_code", "")).strip()
    title = str(data.get("title", "")).strip()
    units = data.get("units")
    teacher_id = data.get("teacher_id")

    if not code or not title or units is None:
        return jsonify({"error": "اطلاعات درس الزامی است"}), 400

    try:
        units = int(units)

        if units <= 0:
            return jsonify({"error": "تعداد واحد نامعتبر است"}), 400

        with get_connection() as conn:
            if teacher_id is not None:
                teacher = conn.execute(
                    "SELECT id FROM teachers WHERE id=?",
                    (teacher_id,)
                ).fetchone()

                if teacher is None:
                    return jsonify({"error": "استاد وجود ندارد"}), 404

            cursor = conn.execute(
                """INSERT INTO courses
                (course_code, title, units, teacher_id)
                VALUES (?, ?, ?, ?)""",
                (code, title, units, teacher_id)
            )

        return jsonify({
            "message": "درس ثبت شد",
            "id": cursor.lastrowid
        }), 201

    except ValueError:
        return jsonify({"error": "تعداد واحد باید عدد صحیح باشد"}), 400

    except Exception:
        return jsonify({"error": "خطا در ثبت درس"}), 500


@course_bp.put("/courses/<int:course_id>")
def update_course(course_id):
    data = request.get_json(silent=True) or {}

    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM courses WHERE id=?",
            (course_id,)
        ).fetchone()

        if row is None:
            return jsonify({"error": "درس پیدا نشد"}), 404

        code = str(data.get("course_code", row["course_code"])).strip()
        title = str(data.get("title", row["title"])).strip()

        try:
            units = int(data.get("units", row["units"]))
        except (ValueError, TypeError):
            return jsonify({"error": "تعداد واحد نامعتبر است"}), 400

        teacher_id = data.get("teacher_id", row["teacher_id"])

        if not code or not title or units <= 0:
            return jsonify({"error": "اطلاعات درس نامعتبر است"}), 400

        if teacher_id is not None:
            teacher = conn.execute(
                "SELECT id FROM teachers WHERE id=?",
                (teacher_id,)
            ).fetchone()

            if teacher is None:
                return jsonify({"error": "استاد وجود ندارد"}), 404

        try:
            conn.execute(
                """UPDATE courses
                SET course_code=?, title=?, units=?, teacher_id=?
                WHERE id=?""",
                (code, title, units, teacher_id, course_id)
            )
        except Exception:
            return jsonify({"error": "خطا در ویرایش درس"}), 400

    return jsonify({"message": "درس ویرایش شد"}), 200


@course_bp.delete("/courses/<int:course_id>")
def delete_course(course_id):
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM courses WHERE id=?",
            (course_id,)
        )

    if cursor.rowcount == 0:
        return jsonify({"error": "درس پیدا نشد"}), 404

    return jsonify({"message": "درس حذف شد"}), 200