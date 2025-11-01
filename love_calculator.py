print("Welcome to the love calculator")

name1=input("what is your name:")
name2 = input("what is their name:")

Combine_string=name1 + name2
lower=Combine_string.lower()

t=lower.count("t")
r=lower.count("r")
u=lower.count("u")
e=lower.count("e")

true=t+r+u+e

l=lower.count("l")
o=lower.count("o")
v=lower.count("v")
e=lower.count("e")

love=l+o+v+e

love_score=int(str(true)+str(love))

if(love_score<10)or(love_score>90):
    print(f"your score is {love_score},you go toghether like coke and mentos")
elif(love_score>=40) and (love_score<=50):
    print(f"your love score is {love_score},you are alright toghether")
else:
    print(f"your score is {love_score}")