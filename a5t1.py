student_marks = {
    "Harsh": 95,
    "Billo": 92,
    "Mahir": 76,
    "Mahin": 89,
    "Alice": 85
}
name = input("Enter the student's name: ")
if name in student_marks:
    print(f"{name}'s marks: {student_marks[name]}")
else:
    print("Student not found in the record.")
