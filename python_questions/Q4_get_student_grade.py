def get_grade(student_grades, student_name):
    try:
        return student_grades[student_name]
    except KeyError:
        return "Student not found in the system"


grades = {"John": 85, "Sara": 92, "Fraol": 78}

print(get_grade(grades, "Sara"))
print(get_grade(grades, "Mark"))
