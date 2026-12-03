import csv
from pathlib import Path

FILE_PATH = Path(__file__).with_name("students.csv")
SUBJECTS = ["Maths", "Physics", "Chemistry", "English"]


def load_students():
    students = []
    if FILE_PATH.exists():
        with FILE_PATH.open("r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    marks = {subject: float(row[subject]) for subject in SUBJECTS}
                    students.append({
                        "roll": row["roll"],
                        "name": row["name"],
                        "marks": marks
                    })
                except (KeyError, ValueError):
                    print("Skipping an invalid row in students.csv.")
    return students


def save_students(students):
    with FILE_PATH.open("w", newline="", encoding="utf-8") as file:
        fieldnames = ["roll", "name"] + SUBJECTS
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for student in students:
            row = {"roll": student["roll"], "name": student["name"]}
            row.update(student["marks"])
            writer.writerow(row)


def average(student):
    return sum(student["marks"].values()) / len(SUBJECTS)


def grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    return "F"


def get_valid_marks(subject):
    while True:
        try:
            mark = float(input(f"Enter {subject} marks (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Value must be between 0 and 100.")
        except ValueError:
            print("Please enter a number.")


def add_student(students):
    roll = input("Enter roll number: ").strip()
    if any(student["roll"] == roll for student in students):
        print("Roll number already exists!")
        return

    name = input("Enter student name: ").strip()
    marks = {subject: get_valid_marks(subject) for subject in SUBJECTS}
    students.append({"roll": roll, "name": name, "marks": marks})
    save_students(students)
    new_student = students[-1]
    print("Student added successfully!")
    print(f"Average: {average(new_student):.2f} Grade: {grade(average(new_student))}")


def display_students(students):
    if not students:
        print("No student records found.")
        return
    print(f'{"Roll":<10}{"Name":<18}{"Average":<12}Grade')
    for student in students:
        avg = average(student)
        print(f'{student["roll"]:<10}{student["name"]:<18}{avg:<12.2f}{grade(avg)}')


def search_student(students):
    roll = input("Enter roll number to search: ").strip()
    for student in students:
        if student["roll"] == roll:
            print("Roll:", student["roll"])
            print("Name:", student["name"])
            for subject, mark in student["marks"].items():
                print(f"{subject}: {mark:g}")
            avg = average(student)
            print(f"Average: {avg:.2f} Grade: {grade(avg)}")
            return
    print("Student not found!")


def performance_ranking(students):
    if not students:
        print("No student records found.")
        return
    ranked = sorted(students, key=average, reverse=True)
    print(f'{"Rank":<8}{"Name":<18}{"Average":<12}Grade')
    for rank, student in enumerate(ranked, start=1):
        avg = average(student)
        print(f'{rank:<8}{student["name"]:<18}{avg:<12.2f}{grade(avg)}')
    topper = ranked[0]
    class_average = sum(average(student) for student in students) / len(students)
    print(f'Topper: {topper["name"]} ({average(topper):.2f})')
    print(f"Class average: {class_average:.2f}")


def weak_subjects(students):
    if not students:
        print("No student records found.")
        return
    found = False
    for student in students:
        weak = [f"{subject} ({mark:g})"
                for subject, mark in student["marks"].items() if mark < 50]
        if weak:
            found = True
            print(f'{student["name"]} (Roll {student["roll"]}): {", ".join(weak)}')
    if not found:
        print("No weak subjects found.")


def delete_student(students):
    roll = input("Enter roll number to delete: ").strip()
    for index, student in enumerate(students):
        if student["roll"] == roll:
            deleted_name = student["name"]
            del students[index]
            save_students(students)
            print(f"Record of {deleted_name} deleted.")
            return
    print("Student not found!")


def main():
    students = load_students()
    while True:
        print("\n===== STUDENT PERFORMANCE ANALYSIS SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Performance Analysis and Ranking")
        print("5. Identify Weak Subjects")
        print("6. Delete Student")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid choice! Please enter 1-7.")
            continue

        if choice == 1:
            add_student(students)
        elif choice == 2:
            display_students(students)
        elif choice == 3:
            search_student(students)
        elif choice == 4:
            performance_ranking(students)
        elif choice == 5:
            weak_subjects(students)
        elif choice == 6:
            delete_student(students)
        elif choice == 7:
            save_students(students)
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Please enter 1-7.")


if __name__ == "__main__":
    main()
