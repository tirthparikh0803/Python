# Task 3: Age Eligibility Checker
try:
    age = int(input("Enter your age: "))
    if age < 0:
        print("Invalid age. Age cannot be negative.")
    elif age >= 18:
        print("You are eligible to vote.")
    else:
        print("You are not eligible to vote.")
except ValueError:
    print("Please enter a valid whole-number age.")
