print("Welcome to leap year detector")

year=int(input("Enter A year to Check Wether it is leap year or not"))

if year%4==0:
    if year%100==0:
        if year%400==0:
            print("the year is leap year")
        else:
            print(f"the {year} is not a leap year")
    else:
            print(f"the {year} is a leap year")
else:
    print(f"the {year} is not a leap year")
     
