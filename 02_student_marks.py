# Task 2: Student Marks Calculator
marks = []

for subject in range(1, 6):
    mark = float(input(f"Enter marks for subject {subject} (0-100): "))
    if not 0 <= mark <= 100:
        print("Invalid marks. Enter a value from 0 to 100.")
        break
    marks.append(mark)

if len(marks) == 5:
    total = sum(marks)
    percentage = total / 500 * 100
    average = total / 5

    print("Total:", total, "/ 500")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Average: {average:.2f}")

    if all(mark >= 35 for mark in marks):
        print("Result: PASS")
    else:
        print("Result: FAIL")
