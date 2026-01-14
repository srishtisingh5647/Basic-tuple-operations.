#Create a tuple of 5 numbers and prints the first and last elements.
numbers = (10, 20, 30, 40, 50)

print("First element:", numbers[0])
print("Last element:", numbers[-1])
#write a program to find the length of a tuple.
numbers = (1, 2, 3, 4, 5)
print("Length of the tuple:", len(numbers))
#Create a tuple of fruits and use a for loop to print each fruit.
fruits = ("apple", "banana", "mango", "orange")
for fruit in fruits:
    print(fruit)
#Create a tuple of fruits and use a for loop to print each fruit.
fruits = ("apple", "banana", "mango", "orange")
if "mango" in fruits:
    print("Element exists in the tuple")
else:
    print("Element does not exist in the tuple")
#write a program to check if an element exists in a tuple.
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
# Concatenate tuples
result = tuple1 + tuple2
print(result)
#Create a tuple with repeated numbers.Use count()to find how many times a number appears.
numbers = (1, 2, 2, 3, 2, 4)
print(numbers.count(2))
#Create a tuple of 10 integers.Use index() to find the position of a specific element.
numbers = (5, 10, 15, 20, 25, 30, 35, 40, 45, 50)
print("Position of 30:", numbers.index(30))
#Create a tuple of 10 integers.Use index() to find the position of a specific element.
numbers = [1, 2, 3, 4, 5]
print(tuple(numbers))
#Convert a tuple into list. modify it and convert them into tuple.
t = (1, 2, 3, 4, 5)
l = list(t)
l.append(6)
t = tuple(l)
#Create a nested tuple (tuple inside tuple) and print its elementsrint(t).
t = (1, 2, (3, 4, 5), 6)
for i in t:
    print(i)
