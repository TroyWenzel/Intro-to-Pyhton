
print("*^*^* Fancy's Famous Foods *^*^*\n")
print("      1. Pizza  -  $15.99")
print("      2. Burger -  $12.50")
print("      3. Salad  -  $9.99")
print("      4. Pasta  -  $13.75")
print("\n*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*")

food = ""
drink = ""
choice = int(input("Enter your choice (1-4):"))
drink_choice = input("Would you like a drink? (+$2.50) (yes/no)").lower()
food_total = 0
drink_total = 0
subtotal = 0
f_tax = 0
d_tax = 0
tax = 0
total_cost = 0

if choice == 1:
    food = "Pizza - $15.99"
    food_total = 15.99
    f_tax = 1.28
elif choice == 2:
    food = "Burger - $12.50"
    food_total = 12.50
    f_tax = 1.00
elif choice == 3:
    food = "Salad - $9.99"
    food_total = 9.99
    f_tax = .80
elif choice == 4:
    food = "Pasta - $13.75"
    food_total = 13.75
    f_tax = 1.10
else:
    print("\nWe do not offer that at this location")
    
if drink_choice == "yes":
    drink = "Yes - $2.50"
    drink_total = 2.50
    d_tax = .2
elif drink_choice == "no":
    drink = "No drink"
else:
    print("\nyou did not say yes or no, so it is no")
    drink = "No drink"

tax = f_tax + d_tax
subtotal = food_total + drink_total
total_cost = tax + food_total + drink_total
    
print("\n*^* Your Order *^*")
print(f"Food: {food}")
print(f"Drink: {drink}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax (8%): ${tax}")
print(f"Total: ${total_cost}")


