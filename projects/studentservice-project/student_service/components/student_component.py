class StudentComponent:

    def __init__(self):
        self.students = {}

    # ثبت دانشجو
    def add_student(self, student_id, name, major):
        if student_id in self.students:
            return "Student already exists"

        self.students[student_id] = {
            "name": name,
            "major": major
        }
        return "Student added successfully"

    # نمایش اطلاعات دانشجو
    def get_student(self, student_id):
        return self.students.get(
            student_id, "Student not found"
        )

    # نمایش همه دانشجویان
    def get_all_students(self):
        return self.students

    # ویرایش اطلاعات دانشجو
    def update_student(self, student_id, name, major):
        if student_id not in self.students:
            return "Student not found"

        self.students[student_id] = {
            "name": name,
            "major": major
        }
        return "Student updated successfully"

    # حذف دانشجو
    def delete_student(self, student_id):
        if student_id not in self.students:
            return "Student not found"

        del self.students[student_id]
        return "Student deleted successfully"