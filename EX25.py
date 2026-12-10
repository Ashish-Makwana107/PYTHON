age = int(input("Enter your age: "))
salary = float(input("Enter your monthly salary: "))

if age >= 21 and salary >= 25000:
    print("You are eligible to apply for the loan.")
elif age < 21 and salary < 25000:
    print("Not eligible: Your age must be at least 21 and your salary must be at least 25,000.")
elif age < 21:
    print("Not eligible: Your age must be at least 21.")
else:
    print("Not eligible: Your salary must be at least 25,000.")