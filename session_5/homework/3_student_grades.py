students = {
    "Ali": {"Math": 18, "Science": 15, "English": 17},
    "Sara": {"Math": 20, "Science": 19, "English": 16},
    "Reza": {"Math": 14, "Science": 13, "English": 12}
}

for name, grades in students.items():
    total = 0
    for subject, grade in grades.items():
        total = total + grade
    average = total / len(grades)
    print(name, "- Average:", average)
