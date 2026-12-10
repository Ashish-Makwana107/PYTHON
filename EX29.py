basic_salary = float(input("Enter basic salary: "))

if basic_salary < 0:
    print("Invalid salary. Please enter a non-negative amount.")
elif basic_salary < 15000:
    bonus_rate = 0.05
elif basic_salary <= 30000:
    bonus_rate = 0.10
elif basic_salary <= 50000:
    bonus_rate = 0.15
else:
    bonus_rate = 0.20

if basic_salary >= 0:
    bonus_amount = basic_salary * bonus_rate
    total_salary = basic_salary + bonus_amount

    print("\nBasic Salary:",basic_salary)
    print("Bonus Rate:",bonus_rate)
    print("Bonus Amount:",bonus_amount)
    print("Total Salary:",total_salary)