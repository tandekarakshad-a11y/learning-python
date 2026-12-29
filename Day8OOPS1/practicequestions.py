# create student class that takes name & marks of 3 subjects as arguments in constructor. Then create a method to print the average

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name, "your avg score is:", sum/3)

s1 = Student("rohit sharma", [99, 98, 97])
s1.get_avg() 

s1.name = "tiger shroff"
s1.get_avg() 

# create account class with 2 attributes - balance & account no.
# create methods for debit, credit & printing the balance

class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

acc1 = Account(10000, 12345)
print(acc1.balance)
print(acc1.account_no)  

class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    # debit method
    def debit(self, amount):
        self.balance -= amount
        print("RS. ", amount, "was debited")
        print("total balance = ", self.get_balance())

    # credit method
    def credit(self, amount):
        self.balance += amount
        print("RS. ", amount, "was credited")
        print("total balance = ", self.get_balance())

    def get_balance(self):
        return self.balance

acc1 = Account(10000, 12345)
acc1.debit(50000)
acc1.credit(90000)
acc1.credit(85400)
acc1.debit(45900)