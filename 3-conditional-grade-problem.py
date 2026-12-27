marks = int(input("Enter your marks: "))
grade = ""
if marks < 0 or marks > 100:
    print("Invalid marks. Please enter a value between 0 and 100.")
    exit()
elif marks >= 90 and marks <= 100:
    grade = "A"
elif marks >= 80 and marks < 90:
    grade = "B"
elif marks >= 70 and marks < 80:
    grade = "C"
else:
    grade = "D"

print(f"Your grade is: {grade}")