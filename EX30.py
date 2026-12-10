num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /, %, **): ").strip()
num2 = float(input("Enter second number: "))

if operator == "+":
    result = num1 + num2
    print("Result:",result)
elif operator == "-":
    result = num1 - num2
    print("Result:",result)
elif operator == "*":
    result = num1 * num2
    print("Result:",result)
elif operator == "/":
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        result = num1 / num2
        print("Result:",result)
elif operator == "%":
    if num2 == 0:
        print("Error: Modulus by zero is not allowed.")
    else:
        result = num1 % num2
        print("Result:",result)
elif operator == "**":
    result = num1 ** num2
    print("Result:",result)
else:
    print("Invalid operator. Please choose from +, -, *, /, %, or **.")