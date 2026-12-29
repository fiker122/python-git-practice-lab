scores = {"John": 85, "Sara": 92, "Fraol": 78}

student_name = input("Enter a student name: ")

try:
    print(scores[student_name])
except KeyError:
    print("Student not found!")
