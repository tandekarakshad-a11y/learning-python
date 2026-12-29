# import random

# randNum = random.randint(1, 6)
# print(randNum) 

# #mini project

# #Guess the number between 1 to 100 

# import random

# target = random.randint (1, 100)

# while True:
#     userChoice = int(input("Guess the target or Quit(Q) : "))
#     if(userChoice == "Q"):
#         break

#     userChoice = int(userChoice)
#     if(userChoice == target):
#         print("Success : Correct Guess!!")
#         break
#     elif(userChoice < target):
#         print("your number was too small. Take a bigger guess ....")
#     else:
#         print("your number was too big. Take a smaller guess ....")

# print("-----GAME OVER-----")  
 

import random

val = random.choice([1, 2, 3])
print(val)  

import random

val = random.choice(['a', 'b', 'c', 'd'])
print(val)

import random
import string

print(string.ascii_letters)  

import random
import string

print(string.ascii_lowercase)  

import random
import string

print(string.ascii_uppercase) 

import random
import string

print(string.digits) 

import random
import string

print(random.choice("hello")) 

import random
import string
charValues = string.ascii_letters + string.digits + string.punctuation

print(charValues) 

import random
import string
charValues = string.ascii_letters + string.digits + string.punctuation

print(random.choice(charValues))


#Random Password Generator

import random
import string

pass_len = 12
charValues = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(pass_len):
    password += random.choice(charValues)

print("your random password is:", password)  

import random
import string

pass_len = 12
charValues = string.ascii_letters + string.digits + string.punctuation

#list comprehension [function for i in range(n)]

res = "X".join ([random.choice(charValues) for i in range(pass_len)])
print(res)   

import random
import string

pass_len = 12
charValues = string.ascii_letters + string.digits + string.punctuation

#list comprehension [function for i in range(n)]

res = "*".join ([random.choice(charValues) for i in range(pass_len)])
print(res)   

import random
import string

pass_len = 12
charValues = string.ascii_letters + string.digits + string.punctuation

#list comprehension [function for i in range(n)]

password = "".join ([random.choice(charValues) for i in range(pass_len)])
print("your random password is:", password)