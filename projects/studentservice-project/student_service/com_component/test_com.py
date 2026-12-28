import win32com.client

student = win32com.client.Dispatch("University.StudentCOM")

print(student.AddStudent(1, "Ali"))

print("Search:")
print(student.GetStudent(1))

print("Delete:")
print(student.DeleteStudent(1))

print("Final Search:")
print(student.GetStudent(1))