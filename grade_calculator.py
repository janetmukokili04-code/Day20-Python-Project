# grade_calculator.py

def calculate_average(grades):
    return sum(grades) / len(grades)

def assign_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def student_report(name, *grades):
    avg = calculate_average(grades)
    grade = assign_grade(avg)
    print(f"Student: {name}")
    print(f"Grades: {grades}")
    print(f"Average: {avg:.2f}")
    print(f"Final Grade: {grade}\n")

# Example reports
student_report("Alice", 85, 90, 78)
student_report("Bob", 60, 72, 65)
student_report("Clara", 95, 92, 88)
