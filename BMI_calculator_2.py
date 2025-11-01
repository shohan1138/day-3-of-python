print("Welcome to the bmi calculator")

weight=float(input("Enter your weight in kg"))
height=float(input("Enter your height in metre"))

bmi=float(weight)/float(height)**2
bmi_in_round=round(bmi)
if bmi_in_round<=18.5:
    print(f"your bmi is {bmi_in_round},You are in underweught")
elif bmi_in_round<=25:
    print(f"your bmi is {bmi_in_round},YoU are in normal shape")
elif bmi_in_round<=30:
    print(f"your bmi is {bmi_in_round},You are in overweight")
elif bmi_in_round<=35:
    print(f"your bmi is {bmi_in_round},You are in OBESE")
else:
    print(f"your bmi is {bmi_in_round},you are in CLINICALLY OBESE")
