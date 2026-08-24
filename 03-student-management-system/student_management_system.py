# ==========================================
#       STUDENT MANAGEMENT SYSTEM
# ==========================================


# Add a new student
def add_student():
    name = input("Enter the name: ")
    age = int(input("Enter the age: "))
    marks = int(input("Enter the marks: "))
    city = input("Enter the city: ")

    student = {
        "name": name,
        "age": age,
        "marks": marks,
        "city": city
    }

    return student


# Display student information
def display_student(student):
    print("\n===== STUDENT INFORMATION =====")
    print("Name   :", student["name"])
    print("Age    :", student["age"])
    print("Marks  :", student["marks"])
    print("City   :", student["city"])


# Check result
def check_result(student):
    if student["marks"] >= 200:
        return "Pass"
    else:
        return "Fail"


# Main program
students = []

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Check Student Result")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        student = add_student()
        students.append(student)

        print("\nStudent added successfully!")

    elif choice == 2:

        if len(students) == 0:
            print("\nNo student records found.")
        else:
            for i, student in enumerate(students, start=1):
                print(f"\n===== STUDENT {i} =====")
                display_student(student)

    elif choice == 3:

        if len(students) == 0:
            print("\nNo student records found.")
        else:
            for i, student in enumerate(students, start=1):
                result = check_result(student)
                print(
                    f"{i}. {student['name']} - {result}"
                )

    elif choice == 4:

        print("\nThank you for using Student Management System!")
        break

    else:

        print("\nInvalid choice!")
