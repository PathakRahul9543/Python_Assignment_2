

#The input() function always returns a string because it accepts user input as text, even if the user enters a number.

#We can convert the input into another data type using type conversion functions like int(), float(), etc.

#Ex
a = input("Enter a number: ")
print(type(a))

b = int(a)
print(type(b))