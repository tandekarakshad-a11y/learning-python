class Person:
    name = "anonymous"

    def changeName(self, name):
        self.name = name

p1 = Person()
p1.changeName("vaibhav sooryawanshi")
print(p1.name)
print(Person.name)

class Person:
    name = "anonymous"

    def changeName(self, name):
        Person.name = name

p1 = Person()
p1.changeName("arshdeep singh")
print(p1.name)
print(Person.name)  

class Person:
    name = "anonymous"

    def changeName(self, name):
        self.__class__.name = "rinku"

p1 = Person()
p1.changeName("rinku singh")
print(p1.name)
print(Person.name) 

class Person:
    name = "anonymous"

    @classmethod
    def changeName(cls, name):
        cls.name = name

p1 = Person()
p1.changeName("shivam dube")
print(p1.name)
print(Person.name)