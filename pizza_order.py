print("Welcome to the pizza Store")
size = input("What size pizza do you want? (S/M/L): ").lower()
add_peparoni = input("Do you want pepperoni? (Y/N): ").lower()
extra_cheese = input("Do you want extra cheese? (Y/N): ").lower()

bill = 0

# size check
if size == 's':
    bill += 15
elif size == 'm':
    bill += 20
elif size == 'l':
    bill += 25
else:
    print("❌ Wrong pizza size")

# pepperoni check
if add_peparoni == 'y':
    if size == 's':
        bill += 2
    else:
        bill += 3

# cheese check
if extra_cheese == 'y':
    bill += 1

print(f"You have to pay ${bill}")
