# Input income of three people
income1 = float(input("Enter income of first person: "))
income2 = float(input("Enter income of second person: "))
income3 = float(input("Enter income of third person: "))

# Calculate average income
average = (income1 + income2 + income3) / 3

# Input monthly income of another person
income = float(input("Enter monthly income: "))

# Check using if-else condition
if income > average:
    print("Monthly income is greater than average income.")
else:
    print("Monthly income is not greater than average income.")

print("Average income =", average)
