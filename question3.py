

pet_type = input("Enter pet type  (dog/cat/bird/hamster): ").lower()
pet_human_age = int(input("Enter your pet's age in human years: "))

early_years = 24
late_years = 4
bird_years = 9
hamster_years = 25

pet_years = 0

if pet_type == "dog" and pet_human_age <=2:
    pet_years = early_years * pet_human_age
elif pet_type == "dog" and pet_human_age > 2:
    pet_years = late_years * (pet_human_age - 2)+(early_years * 2) 
elif pet_type == "cat" and pet_human_age <=2:
    pet_years = early_years * pet_human_age
elif pet_type == "cat" and pet_human_age > 2:
    pet_years = late_years * (pet_human_age - 2)+(early_years * 2) 
elif pet_type == "bird":
    pet_years = bird_years * pet_human_age
elif pet_type == "hamster":
    pet_years = hamster_years * pet_human_age
else:
    print("You did not give the correct information we were asking")
    exit()
    

print("\n~~~ Pet Age Conversion ~~~")
print(f"Pet Type: {pet_type}")
print(f"Human Age: {pet_human_age}")
print(f"Pet Age: {pet_years}")
print(f"\nFun Fact: Your {pet_type} is like a {pet_years}-year-old human!")









