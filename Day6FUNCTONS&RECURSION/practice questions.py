# WAF to print the length of a list (list is the parameter)

cities = ["yavatmal", "nagpur", "nashik", "nanded", "pune", "amravati"]
heroes = ["thor", "ironman", "batman", "shaktiman", "captain america"]

def print_len(list):
    print(len(list))

print_len(cities)    
print_len(heroes)

# WAF to print the elements of a list in a single line (list is the parameter)

cities = ["yavatmal", "nagpur", "nashik", "nanded", "pune", "amravati"]
heroes = ["thor", "ironman", "batman", "shaktiman", "captain america"]

def print_len(list):
    print(len(list))

def print_list(list):
    for item in list:
        print(item, end=" ")  

cities = ["yavatmal", "nagpur", "nashik", "nanded", "pune", "amravati"]
heroes = ["thor", "ironman", "batman", "shaktiman", "captain america"]

def print_len(list):
    print(len(list))

def print_list(list):
    for item in list:
        print(item, end=" ")

print_list(heroes)
print()  

# WAF to find the factorialof n (n is the parameter)

n = 5 
def cal_fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)

cal_fact(97)

#WAF to convert USD to INR

def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val, "USD =", inr_val, "INR")

converter(95) 

# write a recursive function to calculate the sum of first n natural numbers

def cal_sum(n):
    if(n == 0):
        return 0
    return cal_sum(n-1) + n

sum = cal_sum(58)
print(sum)

# write a recursive funtion to print all elements in  a list (use list & index as parameters)

def print_list(list, idx=0):
    if(idx == len(list)):
        return
    print(list[idx])
    print_list(list, idx+1)

fruits = ["mango", "banana", "apple", "litchi"]

print_list(fruits)