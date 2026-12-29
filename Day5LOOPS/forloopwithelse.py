str = "DORAEMON"

for char in str:
    print(char) 

else:
    print("END")  

str = "DORAEMON"

for char in str:
    if(char == 'O'):
        print("O found")
        break
    print(char) 
else:
    print("END")