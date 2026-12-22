meal_price = float(input("How much was the meal? "))
people = int(input("How many people? "))
tip_percentage = float(input("What percentage tip would you like to give? "))
if tip_percentage >= 20:
    print("That's a very generous tip! Thank you so much!")
tip_amount = meal_price * tip_percentage / 100
total = meal_price + tip_amount
if people > 0:
    share = total / people
    print(f"Each person pays ${share:.2f}")
else:
    print("You need at least one person!")