correct_password = "Hieee"

for attempt in range(3 , 0 , -1):
  guess = input("Enter password: ")
  if guess == correct_password:
    print("Access granted.")
    break
  print("Incorrect password. Attempts left:",attempt)
else:
  print("Access denied. Too many failed attempts.")