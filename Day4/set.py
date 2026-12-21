collection = {1, 2, 3, 4, "hello", "world"}

print(collection)
print(type(collection))  

collection = {1, 2, 2, 2, "hello", "world", "world"}

print(collection)
print(len(collection)) 

collection = {} 

print(type(collection))

collection = set() #empty dictionary;
print(type(collection)) 

#set methods

set.add

collection = set() #empty dictionary;
collection.add(1)
collection.add(2)
collection.add(3)
print(collection)   

collection = set() #empty dictionary;
collection.add(1)
collection.add(2)
collection.add(3)
collection.remove(1)
print(collection) 

collection = set() #empty dictionary;
collection.add(1)
collection.add(2)
collection.add("apnacollege") 
collection.add((1, 2, 3))
print(collection) 

collection = set() #empty dictionary;
collection.add(1)
collection.add(2)
collection.add("apnacollege") 
collection.add((1, 2, 3))
print(len(collection))  

set.clear

collection = set() #empty dictionary;
collection.add(1)
collection.add(2)
collection.add("apnacollege") 
collection.add((1, 2, 3))
collection.clear()
print(len(collection)) 

set.pop

collection = {"hello", "suryodayacollege", "world", "coding", "python"}
print(collection.pop()) 
print(collection.pop())  

set.union

set1 = {1, 2, 3}
set2 = {2, 3, 4}
print(set1.union(set2))  

set.intersection

set1 = {1, 2, 3}
set2 = {2, 3, 4}
print(set1.intersection(set2)) 