from flask import Flask, request, jsonify

app = Flask(__name__)

grades = {}


# ثبت نمره دانشجو
@app.route('/grades', methods=['POST'])
def add_grade():
    data = request.get_json()

    student_id = data.get('student_id')
    course = data.get('course')
    score = data.get('score')

    if student_id is None or course is None or score is None:
        return jsonify({"message": "Missing information"}), 400

    grades.setdefault(student_id, [])
    grades[student_id].append({
        "course": course,
        "score": score
    })

    return jsonify({
        "message": "Grade added successfully"
    })


# نمایش نمرات دانشجو
@app.route('/grades/<int:student_id>', methods=['GET'])
def get_grades(student_id):
    return jsonify({
        "student_id": student_id,
        "grades": grades.get(student_id, [])
    })


if __name__ == '__main__':
    app.run(port=5003, debug=True)