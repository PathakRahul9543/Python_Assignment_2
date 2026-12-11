#The id() function returns the unique identity of an object in Python. 
#In CPython, it usually represents the memory address of the object.

#If two variables hold the same value, their IDs may be the same
#or different depending on the type of object.

a = 10
b = 10

print(id(a))
print(id(b))

#Both IDs are usually the same because Python commonly reuses small integer objects.

a = [10]
b = [10]

print(id(a))
print(id(b))

# Both IDs are different because Python creates two separate list objects.