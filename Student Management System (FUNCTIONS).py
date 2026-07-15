# Student Management System using Functions

students = []


def print_student(student):
    print(f"{student['roll_no']} - {student['name']} - {student['age']} - {student['marks']}")


def add_student():
    roll_no = len(students) + 1
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    marks = float(input("Enter marks: "))

    if len(name) < 3:
        print("Name must have at least 3 characters.")
    elif age < 18 or age > 100:
        print("Age must be between 18 and 100.")
    elif marks < 0 or marks > 100:
        print("Marks must be between 0 and 100.")
    else:
        students.append({"roll_no": roll_no, "name": name, "age": age, "marks": marks})
        print(f"Student {roll_no} added successfully.")


def show_students():
    if len(students) == 0:
        print("No students found.")
    else:
        for student in students:
            print_student(student)


def find_topper():
    if len(students) == 0:
        print("No students found.")
    else:
        topper = max(students, key=lambda student: student["marks"])
        print("Topper:")
        print_student(topper)


def find_lowest():
    if len(students) == 0:
        print("No students found.")
    else:
        lowest = min(students, key=lambda student: student["marks"])
        print("Lowest marks student:")
        print_student(lowest)


def sort_by_marks():
    sorted_students = sorted(students, key=lambda student: student["marks"], reverse=True)
    show_student_list(sorted_students)


def sort_by_age():
    sorted_students = sorted(students, key=lambda student: student["age"])
    show_student_list(sorted_students)


def show_student_list(student_list):
    if len(student_list) == 0:
        print("No students found.")
    else:
        for student in student_list:
            print_student(student)


def show_passed_students():
    passed_students = []
    for student in students:
        if student["marks"] >= 50:
            passed_students.append(student)
    print("Passed students:")
    show_student_list(passed_students)


def show_failed_students():
    failed_students = []
    for student in students:
        if student["marks"] < 50:
            failed_students.append(student)
    print("Failed students:")
    show_student_list(failed_students)


def add_status():
    if len(students) == 0:
        print("No students found.")
    else:
        for student in students:
            if student["marks"] >= 50:
                student["status"] = "PASS"
            else:
                student["status"] = "FAIL"
            print_student(student)
            print("Status:", student["status"])


def find_student_by_roll_no(roll_no):
    for student in students:
        if student["roll_no"] == roll_no:
            return student
    return None


def update_student():
    roll_no = int(input("Enter roll number to update: "))
    student = find_student_by_roll_no(roll_no)

    if student is None:
        print("Student not found.")
    else:
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        marks = float(input("Enter new marks: "))

        if len(name) >= 3 and 18 <= age <= 100 and 0 <= marks <= 100:
            student["name"] = name
            student["age"] = age
            student["marks"] = marks
            print("Student updated successfully.")
        else:
            print("Invalid details. Student was not updated.")


def longest_name():
    if len(students) == 0:
        print("No students found.")
    else:
        student = max(students, key=lambda student: len(student["name"]))
        print("Student with longest name:")
        print_student(student)


def shortest_name():
    if len(students) == 0:
        print("No students found.")
    else:
        student = min(students, key=lambda student: len(student["name"]))
        print("Student with shortest name:")
        print_student(student)


def count_passed_students():
    count = 0
    for student in students:
        if student["marks"] >= 50:
            count += 1
    print("Total passed students:", count)


def find_specific_student():
    roll_no = int(input("Enter roll number: "))
    student = find_student_by_roll_no(roll_no)

    if student is None:
        print("Student not found.")
    else:
        print_student(student)


def total_students():
    print("Total students:", len(students))


def show_menu():
    print("\n" + "=" * 46)
    print("          STUDENT MANAGEMENT SYSTEM")
    print("=" * 46)
    print(" 1. Add Student               2. Show Students")
    print(" 3. Find Topper               4. Find Lowest Marks")
    print(" 5. Sort by Marks             6. Sort by Age")
    print(" 7. Passed Students           8. Failed Students")
    print(" 9. Add Pass/Fail Status     10. Update Student")
    print("11. Longest Name             12. Shortest Name")
    print("13. Count Passed             14. Find Student")
    print("15. Total Students           16. Exit")
    print("=" * 42)


def main():
    while True:
        show_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            find_topper()
        elif choice == "4":
            find_lowest()
        elif choice == "5":
            sort_by_marks()
        elif choice == "6":
            sort_by_age()
        elif choice == "7":
            show_passed_students()
        elif choice == "8":
            show_failed_students()
        elif choice == "9":
            add_status()
        elif choice == "10":
            update_student()
        elif choice == "11":
            longest_name()
        elif choice == "12":
            shortest_name()
        elif choice == "13":
            count_passed_students()
        elif choice == "14":
            find_specific_student()
        elif choice == "15":
            total_students()
        elif choice == "16":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")


main()
