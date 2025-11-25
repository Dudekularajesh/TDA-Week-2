# Student Grade Calculator

# List to store all student results
results = []

def calculate_grade(marks):
    """Returns grade and comment based on marks."""
    if marks >= 90:
        return "A+", "Outstanding performance!"
    elif marks >= 80:
        return "A", "Excellent work!"
    elif marks >= 70:
        return "B", "Good job! Keep improving."
    elif marks >= 60:
        return "C", "Fair. You can do better."
    elif marks >= 50:
        return "D", "Needs improvement."
    else:
        return "F", "Fail. Work harder next time."

while True:
    print("\n--- Student Grade Calculator ---")
    
    name = input("Enter Student Name: ")
    marks = float(input("Enter Marks (0–100): "))

    grade, comment = calculate_grade(marks)

    # Storing the result in a list as a dictionary
    results.append({
        "name": name,
        "marks": marks,
        "grade": grade,
        "comment": comment
    })

    print("\nResult Added!")
    print(f"Name: {name}")
    print(f"Marks: {marks}")
    print(f"Grade: {grade}")
    print(f"Comment: {comment}")

    choice = input("\nDo you want to add another student? (yes/no): ").lower()
    if choice != "yes":
        break

# Display all stored results
print("\n\n===== All Student Results =====")
for i, student in enumerate(results, start=1):
    print(f"\nStudent {i}:")
    print(f"Name: {student['name']}")
    print(f"Marks: {student['marks']}")
    print(f"Grade: {student['grade']}")
    print(f"Comment: {student['comment']}")
