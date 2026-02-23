# Grade Calculator Program
# This program calculates total marks, percentage, grade, and pass/fail result.

try:
    print("Enter marks for 5 subjects (out of 100 each):")

    # Taking input for 5 subjects
    subject1_marks = float(input("Subject 1: "))
    subject2_marks = float(input("Subject 2: "))
    subject3_marks = float(input("Subject 3: "))
    subject4_marks = float(input("Subject 4: "))
    subject5_marks = float(input("Subject 5: "))

    # Storing marks in a list for easy validation
    marks_list = [subject1_marks, subject2_marks, subject3_marks,
                  subject4_marks, subject5_marks]

    # Validating marks (should be between 0 and 100)
    for mark in marks_list:
        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100.")

    # Calculating total and percentage
    total_marks = sum(marks_list)
    percentage = total_marks / 5

    # Determining grade based on percentage
    if percentage >= 90:
        grade = "A+ (Outstanding)"
    elif percentage >= 80:
        grade = "A (Excellent)"
    elif percentage >= 70:
        grade = "B (Good)"
    elif percentage >= 60:
        grade = "C (Average)"
    elif percentage >= 50:
        grade = "D (Pass)"
    else:
        grade = "F (Fail)"

    # Checking Pass/Fail condition (Pass if all subjects >= 40)
    if all(mark >= 40 for mark in marks_list):
        result = "Pass"
    else:
        result = "Fail"

    # Displaying results
    print("\n=== RESULT SUMMARY ===")
    print(f"Marks: {marks_list}")
    print(f"Total Marks (out of 500): {total_marks}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")
    print(f"Result: {result}")

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")