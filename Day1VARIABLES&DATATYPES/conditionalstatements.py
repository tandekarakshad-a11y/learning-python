light = input("light color : ")

if (light == "red"):
    print("stop")
elif(light == "yellow"):
    print("look")
elif(light == "green"):
    print("go")
else:  
    print("Light is broken")  

marks = input("marks : ")
if(marks >= "90"):
    print("A grade")
elif(marks >= "80" and marks < "90"):
    print("B grade")
elif(marks >= "70" and marks < "80"):
    print("C grade")
else:
    print("D grade")
