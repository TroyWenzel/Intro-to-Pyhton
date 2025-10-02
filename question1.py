
print("=== Movie Theatre Ticket Prices ===\n")
print("     Child (under 13):   $8")
print("     Adult (13 - 64):    $12")
print("     Senior (65+):       $9")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
total_tickets = int(input("How many tickets do you want? "))
ticket_price = 0
ticket_type = ""
total_cost = 0

if age >= 0 and age <= 12:
    ticket_price = 8
    ticket_type = "Child ($8.00 each)"
elif 13 <= age <= 64:
    ticket_price = 12
    ticket_type = "Adult ($12.00 each)"
elif age >= 65:
    ticket_price = 9
    ticket_type = "Senior ($9.00 each)"
else:
    print("You did not enter an appropriate age.")
    
total_cost = ticket_price * total_tickets

print("\n=== Movie Ticket Receipt ===")
print(f"Customer: {name}")
print(f"Ticket Type: {ticket_type}")
print(f"Quantity: {total_tickets}")
print(f"Total Cost: ${total_cost}")
print("Thank you for your purchase!")