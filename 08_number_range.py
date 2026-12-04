# Check whether a number is within an inclusive range
number = float(input("Enter a number: "))
lower = float(input("Enter lower bound: "))
upper = float(input("Enter upper bound: "))

if lower > upper:
    print("Invalid range: lower bound must not exceed upper bound.")
elif lower <= number <= upper:
    print("Number is within the range.")
else:
    print("Number is outside the range.")
