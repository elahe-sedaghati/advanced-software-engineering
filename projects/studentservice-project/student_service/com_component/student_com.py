import pythoncom
import win32com.server.register


class StudentCOM:
    _public_methods_ = [
        'AddStudent',
        'GetStudent',
        'DeleteStudent'
    ]

    _reg_progid_ = "University.StudentCOM"
    _reg_clsid_ = "{A1234567-1234-4321-9876-123456789ABC}"
    _reg_desc_ = "University Student Management Component"

    def __init__(self):
        self.students = {}

    def AddStudent(self, student_id, name):
        self.students[student_id] = name
        return "Student added successfully"

    def GetStudent(self, student_id):
        return self.students.get(student_id, "Student not found")

    def DeleteStudent(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            return "Student deleted successfully"
        return "Student not found"


if __name__ == '__main__':
    win32com.server.register.UseCommandLine(StudentCOM)