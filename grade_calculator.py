def calculate_total(marks):
    return sum(marks)


def calculate_percentage(marks):
    if not marks:
        raise ValueError("Marks list cannot be empty")

    return calculate_total(marks) / len(marks)


def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


if __name__ == "__main__":
    marks = [85, 90, 78, 88, 95]

    total = calculate_total(marks)
    percentage = calculate_percentage(marks)
    grade = calculate_grade(percentage)

    print("STUDENT GRADE CALCULATOR")
    print("------------------------")
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Percentage:", percentage, "%")
    print("Grade:", grade)
