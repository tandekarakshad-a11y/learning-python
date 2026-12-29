class Student:
    college_name = "ABC College"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in Database..")

s1 = Student("pawan",98)
print(s1.name, s1.marks)  

s2 = Student("Atish",75)
print(s2.name, s2.marks) 

print(s2.college_name)    

class Student:
    college_name = "ABC College"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in Database..")

s1 = Student("pawan",98)
print(s1.name, s1.marks)  

s2 = Student("Atish",75)
print(s2.name, s2.marks) 

print(Student.college_name)

class Student:
    college_name = "ABC College"
    name = "anonymous" #class attr

    def __init__(self, name, marks):
        self.name = name #class attr
        self.marks = marks
        print("adding new student in Database..")

s1 = Student("pawan",98)
print(s1.name)   
