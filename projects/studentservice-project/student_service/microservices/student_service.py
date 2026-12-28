from flask import Flask, request, jsonify

app = Flask(__name__)

students = {}


# ثبت دانشجو
@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()

    student_id = data['id']
    name = data['name']

    students[student_id] = name

    return jsonify({
        "message": "Student added successfully"
    })


# جستجوی دانشجو
@app.route('/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    if student_id in students:
        return jsonify({
            "id": student_id,
            "name": students[student_id]
        })

    return jsonify({
        "message": "Student not found"
    }), 404


if __name__ == '__main__':
    app.run(port=5002, debug=True)