def reverse_dictionary(grades):
    reversed_grades = {}

    for student, grade in grades.items():
        if grade not in reversed_grades:
            reversed_grades[grade] = []

        reversed_grades[grade].append(student)

    return reversed_grades


grades = {"John": "A", "Sara": "B", "Musa": "A"}
print(reverse_dictionary(grades))
