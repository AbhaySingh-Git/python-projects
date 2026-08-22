# ==========================================
#       STUDENT MARKS CALCULATOR
# ==========================================

# Get total marks
def get_total(maths, science, hindi, english, computer):
    return maths + science + hindi + english + computer

# Calculate percentage
def get_percentage(total):
    return total / 5

# Check pass or fail
def check_result(percentage):
    if percentage >= 40:
        return "Pass"
    else:
        return "Fail"

# Calculate grade
def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 40:
        return "E"
    else:
        return "F"

# Student information
name = input("Enter the name: ")

maths = int(input("Enter marks of Maths: "))
science = int(input("Enter marks of Science: "))
hindi = int(input("Enter marks of Hindi: "))
english = int(input("Enter marks of English: "))
computer = int(input("Enter marks of Computer: "))

# Calculate total
total_marks = get_total(
    maths,
    science,
    hindi,
    english,
    computer
)

# Calculate percentage
percentage = get_percentage(total_marks)

# Check result
result = check_result(percentage)

# Calculate grade
grade = get_grade(percentage)

# Display final result
print("\n===== STUDENT RESULT =====")
print("Name       :", name)
print("Total Marks:", total_marks)
print("Percentage :", percentage, "%")
print("Result     :", result)
print("Grade      :", grade)
