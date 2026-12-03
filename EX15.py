marks = float(input("Enter student marks: "))
attendance = float(input("Enter attendance percentage: "))

if marks > 85 and attendance > 90:
  print("The student qualifies for the scholarship.")
else:
  print("The student does not qualify for the scholarship.")