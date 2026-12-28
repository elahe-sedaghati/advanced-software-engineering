from student_component import StudentComponent

student = StudentComponent()

print(student.add_student(1, "Ali", "Computer Engineering"))
print(student.add_student(2, "Sara", "Software Engineering"))

print("All Students:")
print(student.get_all_students())

print("Search:")
print(student.get_student(1))

print("Update:")
print(student.update_student(1, "Ali", "IT"))

print("Delete:")
print(student.delete_student(2))

print("Final Students:")
print(student.get_all_students())