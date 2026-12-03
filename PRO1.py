
print("-------------WELCOME TO PIZZA HURT--------------")
print("\nWe have above given Menu right now...")

Menu = ["Burger","Cheez-Pizza","Vegetable-pizza","Garlic-bread","Veg-panner wrap","Francky","Loaded-Fries"]
print(Menu)
print("\nWhat would you want to have...??")

order=input("Enter your order:")
name=input("Enter the Customer Name:")
price=int(input("Enter the Price of the order:"))


print("ARE YOU AN REGULAR-CUSTOMER OR NEW-CUSTOMER..??")
cus=input("Enter your customer status:")

if cus == "REGULAR_CUSTOMER":
    print("CONGRATULATIONS!! YOU GOT 20% OF DUE TO REGULAR CUSTOMER ...")
    finalprice = price - (price/5) 
    print("YOUR ORDER PAYMENT IS -> ",finalprice)
elif cus == "NEW_CUSTOMER":
    print("CONGRATULATIONS!! YOU GOT 50% OF DUE TO NEW CUSTOMER & BECOMING OUR FAMILY ...!!")
    finalprice = price - (price/2) 
    print("YOUR ORDER PAYMENT IS -> ",finalprice)
else:
    print("YOUR ORDER PAYMENT IS -> ",finalprice)

print("Thankyou for Order....HAVE A NICE DAY!!")
