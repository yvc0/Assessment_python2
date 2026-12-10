
# Student Management System

students = {}


# Function 1: Add Student
def add_student():

    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("Student ID Already Exists!")
        return

    name = input("Enter Student Name: ")
    course = input("Enter Course Name: ")

    marks = []

    for i in range(1, 4):
        mark = float(input(f"Enter Subject {i} Marks: "))

        if mark < 0 or mark > 100:
            print("Invalid Marks! Enter between 0 and 100.")
            return

        marks.append(mark)

    students[student_id] = {
        "name": name,
        "course": course,
        "marks": marks
    }

    print("Student Registered Successfully!")


# Function 2: Calculate Percentage
def calculate_percentage(marks):

    percentage = sum(marks) / len(marks)

    return percentage


# Function 3: Calculate Grade
def calculate_grade(percentage):

    if percentage >= 90:
        return "A Grade"

    elif percentage >= 75:
        return "B Grade"

    elif percentage >= 60:
        return "C Grade"

    elif percentage >= 40:
        return "D Grade"

    else:
        return "Fail"


# Function 4: Display All Students
def display_students():

    if len(students) == 0:
        print("No Student Records Found!")
        return

    print("\n----- STUDENT DETAILS -----")

    for student_id, details in students.items():

        percentage = calculate_percentage(
            details["marks"]
        )

        grade = calculate_grade(percentage)

        print("\nStudent ID:", student_id)
        print("Name:", details["name"])
        print("Course:", details["course"])
        print("Marks:", details["marks"])
        print("Percentage:", percentage)
        print("Grade:", grade)


# Function 5: Search Student
def search_student():

    student_id = input("Enter Student ID to Search: ")

    if student_id in students:

        details = students[student_id]

        percentage = calculate_percentage(
            details["marks"]
        )

        print("\nStudent Found!")
        print("Name:", details["name"])
        print("Course:", details["course"])
        print("Marks:", details["marks"])
        print("Percentage:", percentage)
        print("Grade:", calculate_grade(percentage))

    else:
        print("Student Not Found!")


# Function 6: Update Marks
def update_marks():

    student_id = input("Enter Student ID: ")

    if student_id in students:

        marks = []

        for i in range(1, 4):
            mark = float(input(f"Enter New Subject {i} Marks: "))

            if mark < 0 or mark > 100:
                print("Invalid Marks!")
                return

            marks.append(mark)

        students[student_id]["marks"] = marks

        print("Marks Updated Successfully!")

    else:
        print("Student Not Found!")


# Function 7: Delete Student
def delete_student():

    student_id = input("Enter Student ID to Delete: ")

    if student_id in students:

        del students[student_id]

        print("Student Deleted Successfully!")

    else:
        print("Student Not Found!")


# Main Program
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_marks()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
