ch = input("Enter a single character: ").lower()

if len(ch) != 1:
    print("Please enter a single alphabetic letter.")
elif ch in ("a", "e", "i", "o", "u"):
    print(ch,"is a vowel.")
else:
    print(ch,"is a consonant.")