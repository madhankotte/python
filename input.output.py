name = input("What is your name? ")
print("Hello, " + name + "! Welcome to Python programming.")

name = input("madhan")
print("Hello, " + name + "! Welcome to Python programming.")    


number = input("give a number: ")
print(type(number))  # Output: <class 'str'>


a = input("Enter a number: ")
b = input("Enter another number: ")

print(a,b, sep="-")  # Output: 5-10 (if user inputs 5 and 10)")


a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter a third number: "))
d = int(input("Enter a fourth number: "))
print(a,b,c,d, sep="- ")  # Output: 5-10-15-20 (if user inputs 5, 10, 15, and 20)