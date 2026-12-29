class Student:
    name = "sahil"
    def __init__(self):
        print(self)
        print("adding new student in Database..")

s1 = Student()    

class Student:
    name = "sahil"
    def __init__(self):
        print(self)
        print("adding new student in Database..")

s1 = Student()
print(s1)  

class Student:
    def __init__(self, fullname):
        self.name = fullname
        print("adding new student in Database..")

s1 = Student("pawan")
print(s1.name)  

class Student:
    def __init__(abcd, fullname):
        abcd.name = fullname
        print("adding new student in Database..")

s1 = Student("pawan")
print(s1.name)  

class Student:
    def __init__(self, fullname):
        self.name = fullname
        print("adding new student in Database..")

s1 = Student("pawan")
print(s1.name)  

s2 = Student("Atish")
print(s2.name)  

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in Database..")

s1 = Student("pawan",98)
print(s1.name, s1.marks)  

s2 = Student("Atish",75)
print(s2.name, s2.marks)  

class Student:

    # default constructors
    def __init__(self):
        pass

    # parameterized constructors
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in Database..")

s1 = Student("pawan",98)
print(s1.name, s1.marks)  

s2 = Student("Atish",75)
print(s2.name, s2.marks)