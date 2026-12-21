age = 21 

if(age >= 18):
    print("You are eligible to vote")

age = 16 

if(age >= 18):
    print("You are eligible to vote") 

age = 21 

if(age >= 18):
    print("You are eligible to vote")
    print("You can also apply for driving license")

age = 21 

if(True):
    print("You are eligible to vote")
    print("You can also apply for driving license") 

light = "green"

if(light == "green"):
    print(" go")
elif(light == "yellow"):
    print("wait")
elif(light == "red"):
    print("stop") 

print("end of program") 

num = 10

if(num % 2 == 0):
    print("even") 

num = 6

if(num > 2):
    print("greater than 2")
elif(num > 3):
    print("greater than 3")
elif(num > 4):
    print("greater than 4") 

light = "brown"

if(light == "green"):
    print(" go")
elif(light == "yellow"):
    print("wait")
elif(light == "red"):
    print("stop") 
else:
    print("invalid light color") 

light = "purple"

if(light == "green"):
    print(" go")
elif(light == "yellow"):
    print("wait")
elif(light == "red"):
    print("stop") 
else:
    print("invalid light color") 

age = 56
if(age >= 18):
    print("You are eligible to vote") #indentation
else:
    print("You cannot apply for driving license") 

marks = int(input("enter student marks :"))

if(marks >= 90):
    grade = "A"
elif(marks >= 80):
    grade = "B"
elif(marks >= 70):
    grade = "C"
else:
    grade = "D"

print("grade of the student ->", grade) 

#nesting ek statement ko dusre statement me ikhna usse nesting kehte hai

age = 95

if(age >= 18):
    if(age >= 90):
        print("You are eligible to vote")
    else:
        print("You are  eligible to drive")
else:
    print("You cannot drive")