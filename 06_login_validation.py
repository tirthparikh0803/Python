# Task 6: Username and Password Validation
username = input("Enter username: ")
password = input("Enter password: ")

if not username.strip():
    print("Username cannot be empty.")
else:
    print("Username is valid.")

if len(password) < 8:
    print("Password must contain at least 8 characters.")
else:
    print("Password meets the minimum length requirement.")
