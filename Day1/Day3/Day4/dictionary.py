# info = {
#     "key" : "value",
#     "name" : "apnacollege",
#     "learning" : "coding",
#     "age" : 35,
#     "is_adult" : True,
#     "marks" : 94.4
# }
# print(info) 

# info = {
#     "name" : "apnacollege",
#     "subjects" : ["python", "C", "Java"],
#     "topics" : ("dict", "set"),
#     "age" : 35,
#     "is_adult" : True,
#     "marks" : 94.4
# }
# print(info)  

# info = {
#     "name" : "apnacollege",
#     "subjects" : ["python", "C", "Java"],
#     "topics" : ("dict", "set"),
#     "age" : 35,
#     "is_adult" : True,
#     12.99 : 94.4
# }
# print(type(info)) 

# info = {
#     "name" : "apnacollege",
#     "subjects" : ["python", "C", "Java"],
#     "topics" : ("dict", "set"),
#     "age" : 35,
#     "is_adult" : True,
#     "marks" : 94.4
# }
# print(info["name"])
# print(info["topics"])
# print(info["subjects"]) 

# info = {
#     "name" : "apnacollege",
#     "subjects" : ["python", "C", "Java"],
#     "topics" : ("dict", "set"),
#     "age" : 35,
#     "is_adult" : True,
#     "marks" : 94.4
# }
# info["name"] = "akshad"
# info["surname"] = "tandekar"
# print(info) 

# info = {
#     "name" : "apnacollege",
#     "subjects" : ["python", "C", "Java"],
#     "topics" : ("dict", "set"),
#     "age" : 35,
#     "is_adult" : True,
#     "marks" : 94.4
# }

# null_dict = {}
# null_dict["name"] = "apnacollege"
# print(null_dict) 

# #dictionary methods

# #myDict.keys

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(list(student.keys())) 

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(len(list(student.keys())))

# #myDict.values

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(student.keys())

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(list(student.keys())) 

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(len(list(student.keys())))

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(student.values())

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(len(list(student.values()))) 

# #myDict.items

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(student.items()) 

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(list(student.items())) 

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(len(list(student.items()))) 

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# pairs = list(student.items())
# print(pairs[0]) 

# #myDict.get

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print(student["name"])
# print(student.get("name")) 

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }

# print(student.get("name2"))

# student = {
#     "name" : "sahil lawankar",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 85,
#         "math" : 94,
#     }
# }
# print("BEFORE")
# print(student["name2"])
# print("AFTER")

# #myDict.update

student = {
    "name" : "sahil lawankar",
    "subjects" : {
        "phy" : 97,
        "chem" : 85,
        "math" : 94,
    }
}
student.update({"city" : "delhi"})
print(student)  

student = {
    "name" : "sahil lawankar",
    "subjects" : {
        "phy" : 97,
        "chem" : 85,
        "math" : 94,
    }
}

new_dict = {"city" : "delhi", "age" :16}
student.update(new_dict)
print(student)  

student = {
    "name" : "sahil lawankar",
    "subjects" : {
        "phy" : 97,
        "chem" : 85,
        "math" : 94,
    }
}

new_dict = {"name" : "sahil lawankar", "age" :16}
student.update(new_dict)
print(student)