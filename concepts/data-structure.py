# Data structures
# List
my_list = [1, 2, 3, 4, 5]
print(my_list)

# Tuple
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple)

# Set
my_set = {1, 2, 3, 4, 5}
print(my_set)

# Dictionary
my_dict = {"name": "Nilesh", "age": 25}
print(my_dict)

## List operations
# Append
my_list.append(6)
print("After appending 6:", my_list)

# Remove
my_list.remove(3)
print("After removing 3:", my_list)

# Pop
popped_element = my_list.pop()
print("Popped element:", popped_element)

# Sort
my_list.sort()
print("Sorted list:", my_list)

# Reverse
my_list.reverse()
print("Reversed list:", my_list)

# Clear
my_list.clear()
print("Cleared list:", my_list)

## Tuple operations
# Count
count_of_2 = my_tuple.count(2)
print("Count of 2 in tuple:", count_of_2)

# Index
index_of_3 = my_tuple.index(3)
print("Index of 3 in tuple:", index_of_3)

## Set operations
# Add
my_set.add(6)
print("After adding 6:", my_set)    

# Remove
my_set.remove(2)
print("After removing 2:", my_set)  

# Union
set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1.union(set2)
print("Union of set1 and set2:", union_set)

# Intersection
intersection_set = set1.intersection(set2)
print("Intersection of set1 and set2:", intersection_set)   

# Difference
difference_set = set1.difference(set2)
print("Difference of set1 and set2:", difference_set)

# Symmetric Difference
symmetric_difference_set = set1.symmetric_difference(set2)
print("Symmetric Difference of set1 and set2:", symmetric_difference_set)

# Dictionary operations
# Get
name = my_dict.get("name")
print("Name from dictionary:", name)

# Keys
keys = my_dict.keys()
print("Keys in dictionary:", keys)  

# Values
values = my_dict.values()
print("Values in dictionary:", values)

# Items
items = my_dict.items()
print("Items in dictionary:", items)

# Update
my_dict.update({"age": 26})
print("Updated dictionary:", my_dict)

# Delete
del my_dict["age"]
print("Dictionary after deleting age:", my_dict)

# Clear
my_dict.clear()
print("Cleared dictionary:", my_dict)

## Nested Data Structures
# Nested List
nested_list = [[1, 2, 3], [4, 5, 6]]
print("Nested List:", nested_list)

# Nested Dictionary
nested_dict = {"person1": {"name": "Nilesh", "age": 25}, "person2": {"name": "John", "age": 30}}
print("Nested Dictionary:", nested_dict)

# Nested Set
nested_set = {frozenset({1, 2}), frozenset({3, 4})}
print("Nested Set:", nested_set)    

# Nested Tuple
nested_tuple = ((1, 2), (3, 4))
print("Nested Tuple:", nested_tuple)

## List Comprehension
squared_list = [x**2 for x in range(5)]
print("Squared List using List Comprehension:", squared_list)

# Dictionary Comprehension
squared_dict = {x: x**2 for x in range(5)}
print("Squared Dictionary using Dictionary Comprehension:", squared_dict)

# Set Comprehension
squared_set = {x**2 for x in range(5)}
print("Squared Set using Set Comprehension:", squared_set)

# Tuple Comprehension (using generator expression)
squared_tuple = tuple(x**2 for x in range(5))
print("Squared Tuple using Tuple Comprehension:", squared_tuple)

### Data Structure Operations
# Length
print("Length of my_list:", len(my_list))
print("Length of my_tuple:", len(my_tuple))
print("Length of my_set:", len(my_set))
print("Length of my_dict:", len(my_dict))

# Membership Testing
print("Is 3 in my_list?", 3 in my_list)
print("Is 3 in my_tuple?", 3 in my_tuple)
print("Is 3 in my_set?", 3 in my_set)
print("Is 'name' in my_dict?", 'name' in my_dict)

# Iteration
print("Iterating through my_list:")
for item in my_list:
    print(item)

# Iterating through my_tuple:
print("Iterating through my_tuple:")
for item in my_tuple:
    print(item)

# Iterating through my_set:
print("Iterating through my_set:")
for item in my_set:
    print(item)

# Iterating through my_dict:
print("Iterating through my_dict:")
for key, value in my_dict.items():
    print(f"{key}: {value}")

# Nested Data Structure Iteration
print("Iterating through nested_list:")
for sublist in nested_list:
    for item in sublist:
        print(item)

# Iterating through nested_dict:
print("Iterating through nested_dict:")
for person, details in nested_dict.items():
    print(f"{person}:")
    for key, value in details.items():
        print(f"  {key}: {value}")

# Iterating through nested_set:
print("Iterating through nested_set:")
for subset in nested_set:
    for item in subset:
        print(item)

