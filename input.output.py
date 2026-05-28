from ctypes.wintypes import FLOAT
import numbers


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


# example

number1 = int(input("Enter the first number: "))
print("The first number is:", number1)  # Output: The first number is: 5 (if user inputs 5)


pi= FLOAT(input("Enter the value of pi: "))
print("The value of pi is:", pi)  # Output: The value of pi is: 3.14 (ifuser inputs 3.14)

a =input()
x,y,z = a.split()
sum = int(x) + int(y) + int(z)
print(sum)  # Output: The sum of the three numbers is: 30 (if user inputs "10 10 10")

inp = input("Enter name and age: ")
name, age = inp.split()
print("Name:", name, "Age:", age)  # Output: Name: John Age: 30 (if user inputs "John 30")
 

n = int(input("Enter a number: "))
print("Countdown:5 4 3 2 1", n)  # Output: The number you entered is: 5 (if user inputs 5)   


x,y = input("Enter two numbers separated by space: ").split()
sum = int(x) + int(y)
print("ADDITION:",sum, "SUBTRACTION:",int(x)-int(y), "MULTIPLICATION:",int(x)*int(y))  # Output: ADDITION: 15 SUBTRACTION: -5 MULTIPLICATION: 50 (if user inputs "5 10")


inp = input("Enter your name and age: ")
a=10
b=20
print(10<20)  # Output: True
print(10>20)  # Output: False


print(10<=20)  # Output: True
print(10>=20)  # Output: False
 
print(10==20)  # Output: False
print(10!=20)  # Output: True   

print(10<20 and 5>3)  # Output: True
print(10<20 or 5<3)   # Output: True   
print(not(10<20))  # Output: False
print(not(10>20))  # Output: True


# Example 11
