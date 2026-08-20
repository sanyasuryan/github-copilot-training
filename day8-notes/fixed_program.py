def calculate_average(numbers):
    """Calculate and return the arithmetic average of a list of numbers.

    Args:
        numbers: A non-empty list of numeric values.

    Returns:
        The arithmetic average of the values.

    Raises:
        ValueError: If numbers is empty.
    """
    if not numbers:
        raise ValueError("The grades list cannot be empty.")

    total = sum(numbers)
    average = total / len(numbers)
    return average


def get_grade(average):
    """Convert a numeric average into a letter grade.

    Args:
        average: The student's numeric average.

    Returns:
        A letter grade from "A" through "F".
    """
    if average >= 90:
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
    """Calculate and display a student's average and letter grade.

    Args:
        name: The student's name.
        grades: A non-empty list of the student's grades.
    """
    average = calculate_average(grades)
    grade = get_grade(average)
    print("Student: " + name)
    print(f"Average: {average}")
    print("Grade: " + grade)


grades = [85, 90, 78, 92]
display_result("Sanya", grades)