
# Take password from the user
password = input("Enter your password: ")

# Check password length
if len(password) >= 8:
    print("Password is valid.")
else:
    print("Password must be at least 8 characters long.")
