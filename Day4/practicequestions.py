# #store following word meanings in apython dictionary

# #table : "a piece of furtinure", "list of facts & figures"
# #cat : "a small animal"

# dictionary = {
#     "cat" : "a small animal", 
#     "table" : ["a piece of furniture", "list of facts & figures"]
# }

# print(dictionary)

# #You are given a list of subjects for students .Assume one classroom is required for 1 subject .How many classrooms are needed by all students.

# #"python", "java", "C++", "python", "javascript",
# #"java", "python", "java", "C++", "C"

# subjects = {
#     "python", "java", "c++", "python", "javascript",
#     "java", "python", "java", "c++", "C"
# }
# print(subjects) 

# subjects = {
#     "python", "java", "c++", "python", "javascript",
#     "java", "python", "java", "c++", "C"
# }
# # print(len(subjects))  

# #WAP to enter marks of 3 subjects from the user and store them in a dictionary.Start with an empty dictionary & add one by one.Use subject name as key & marks as value.
# marks = {}

# x = int(input("enter coi : "))
# marks.update({"coi" : x})  

# x = int(input("enter ids : "))
# marks.update({"ids" : x}) 

# x = int(input("enter uhv : "))
# marks.update({"uhv" : x}) 

# x = int(input("enter mfds : "))
# marks.update({"mfds" : x})

# x = int(input("enter oops : "))
# marks.update({"oops" : x})

# print(marks) 

#Figure out a way to store 9 & 9.0 as separate values in the set 

values = {9, "9.0"}
print(values)  

values = {9, 9.0}
print(values) 

values = {9, 9.25}
print(values)  

values = {9, 9.25, 8, 8.0}
print(values) 

values = {"9", 9.0}
print(values) 

values = {
    ("float", 9.0),
    ("int", 9)
}
print(values)