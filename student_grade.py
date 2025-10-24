# Classify student grades based on marks

def assign_grades(marks: dict) -> dict:
    grades = {}
    for name, score in marks.items():
        if 90 <= score <= 100:
            grades[name] = 'A'
        elif 75 <= score <= 89:
            grades[name] = 'B'
        elif 60 <= score <= 74:
            grades[name] = 'C'
        else:
            grades[name] = 'D'
    return grades


if __name__ == "__main__":
    marks = {'Ash': 92, 'Ben': 74, 'Cara': 65, 'Dan': 48, 'Eli': 89}
    result = assign_grades(marks)
    print(result)