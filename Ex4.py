# Ex4.py - Check discount eligibility based on age
age_input = input("Enter your age: ")
age = int(age_input)

# Check age validity
if age < 0 or age > 120:
    print("Invalid age! Please enter a number between 0 and 120.")
else:
    # Determine discount eligibility
    if age <= 19:
        print("You qualify for student discounts.")
    elif 20 <= age <= 54:
        print("You qualify for no age-related discounts.")
    else:
        print("You can receive senior discounts.")
