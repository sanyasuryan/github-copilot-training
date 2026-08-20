def calculate_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return average


def get_grade(average):
    if average > 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def display_result(name, grades):
    average = calculate_average(grades)
    grade = get_grade(average)
    print("Student: " + name)
    print("Average: " + average)
    print("Grade: " + grade)


grades = [85, 90, 78, 92]
display_result("Sanya", grades)
