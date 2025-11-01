print("Welcome to the rolllercoaster ride")

height = int(input("What is your height in cm: "))
age= int (input("what is your age in year"))
bill=0
if height >= 120:
    # print("you can ride the rollercoaster")
    if age<=12:
        bill+=5
        print("Child ticket is $5")
    elif age<=18:
        bill+=7
        print("Teenager ticket is $7")
    elif age>=18 and age<45:
        bill+=12
        print("Adult ticket is $12")
    elif age>=45 and age<=55:
        print("You Can ride for free")
        bill==0
        
    photo=input("Do you want to photo taken ? Y/N :")
    if photo=='Y'or'y':
        bill+=3
        print(f"You Have to pay ${bill}")

else:
    print("you need to grow in order to ride the rollercoaster.")
