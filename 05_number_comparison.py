# Task 5: Number Comparison
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print("The first number is greater.")
elif a == b:
    print("Both numbers are equal.")
else:
    print("The first number is smaller.")

print("Both numbers are positive:", a > 0 and b > 0)
