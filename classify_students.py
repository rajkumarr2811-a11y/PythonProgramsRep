# Classify students as Passed or Failed based on marks

def classify_students(students: dict, pass_mark: int) -> None:
    passed = [name for name, mark in students.items() if mark >= pass_mark]
    failed = [name for name, mark in students.items() if mark < pass_mark]

    print(f"Passed: {passed}")
    print(f"Failed: {failed}")


if __name__ == "__main__":
    students = {'Alice': 85, 'Bob': 40, 'Charlie': 55, 'David': 30, 'Eve': 90}
    pass_mark = 50
    classify_students(students, pass_mark)