number = int(input("Enter a number: "))

if number < 0:
    print("Negative numbers are not palindromes.")
else:
    original = number
    reversed_num = 0
    temp = number

    while temp > 0:
        digit = temp % 10
        reversed_num = reversed_num * 10 + digit
        temp //= 10

    if original == reversed_num:
        print(reversed_num,"is a palindrome.")
    else:
        print(reversed_num,"is not a palindrome.")