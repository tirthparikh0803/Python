# Simple interest = (Principal * Rate * Time) / 100
principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual interest rate (%): "))
time = float(input("Enter time in years: "))

if principal < 0 or rate < 0 or time < 0:
    print("Values cannot be negative.")
else:
    interest = principal * rate * time / 100
    print(f"Simple interest: ₹{interest:.2f}")
