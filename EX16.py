num = int(input("Enter an integer: "))

if 100 <= abs(num) <= 999 and abs(num) % 10 == 7:
  print("The number is a 3-digit number and its last digit is 7.")
else:
  print("The number does not meet both conditions.")