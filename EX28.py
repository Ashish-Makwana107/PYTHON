travel_class = input("Enter travel class (1A, 2A, 3A, SL, GEN): ")
age = int(input("Enter passenger age: "))

if age < 0:
    print("Invalid age. Please enter a non-negative age.")
    base_fare = None
elif travel_class == "1A":
    base_fare = 2500.0
elif travel_class == "2A":
    base_fare = 1500.0
elif travel_class == "3A":
    base_fare = 1000.0
elif travel_class == "SL":
    base_fare = 400.0
elif travel_class == "GEN":
    base_fare = 150.0
else:
    print("Invalid travel class. Choose from 1A, 2A, 3A, SL, or GEN.")
    base_fare = None

if base_fare is not None:
    if age < 5:
        discount_rate = 1.0      # 100% discount (free travel)
        category = "Child (Under 5)"
    elif age <= 12:
        discount_rate = 0.50     # 50% child discount
        category = "Child (5-12)"
    elif age >= 60:
        discount_rate = 0.25     # 25% senior citizen concession
        category = "Senior Citizen (60+)"
    else:
        discount_rate = 0.0      # Standard adult fare
        category = "Adult (13-59)"

    final_fare = base_fare * (1 - discount_rate)
    print("\nPassenger Category:",category)
    print("Base Fare ₹",base_fare)
    print("Discount:",discount_rate)
    print("Final Ticket Fare: ₹",final_fare)