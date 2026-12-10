marks = float(input("Enter marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks. Please enter a value between 0 and 100.")
elif marks >= 90:
    print("Grade: A+ (Outstanding)")
elif marks >= 80:
    print("Grade: A (Excellent)")
elif marks >= 70:
    print("Grade: B (Very Good)")
elif marks >= 60:
    print("Grade: C (Good)")
elif marks >= 50:
    print("Grade: D (Satisfactory)")
elif marks >= 35:
    print("Grade: E (Pass)")
else:
    print("Grade: F (Fail)")