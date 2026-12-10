correct_password = "SecretPassword123"
max_attempts = 3
attempts = 0

while attempts < max_attempts:
    entered_password = input("Enter your password: ")
    attempts += 1

    if entered_password == correct_password:
        print("Access granted!")
        break
    else:
        remaining = max_attempts - attempts
        if remaining > 0:
            print("Incorrect password...attempt remaining:",remaining)
        else:
            print("Incorrect password. Maximum attempts reached. Access denied.")