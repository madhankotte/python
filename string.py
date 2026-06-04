str = "PYTHON"

print(str) # Output: PYTHON
print(str[0]) # Output: P
print(str[1]) # Output: Y
print(str[2]) # Output: T
print(str[3]) # Output: H
print(str[4]) # Output: O
print(str[5]) # Output: N
print(str[0:3]) # Output: PYT
print(str[2:4]) # Output: TH

print(str[-1]) # Output: N
print(str[-2]) # Output: O 
print(str[-3]) # Output: H
print(str[-4]) # Output: T
print(str[-5]) # Output: Y
print(str[-6]) # Output: P



# String slicing with step

s = "hello_world"

print(s[8]) # Output: r
print(s[7]) # Output: d
print(s[6]) # Output: l
print(s[::2]) # Output: he
print(s[1::2]) # Output: el_ol
print(s[::-1]) # Output: dlrow_olleh
print(s[0:]) # Output: hello
print(s[:]) # Output: hello_world
print(s[0:5]) # Output: hello
print(s[6:11]) # Output: world
print(s[::2]) # Output: hlowrd
print(s[2:8:2]) # Output: el_ol

#string = concatination of two strings

c = "Hello" + " " + "World"
print(c) # Output: Hello World  


first_name  = "madhan"
last_name = "kotte"
full_name = first_name + " " + last_name
print(full_name) # Output: madhan kotte

#string length

str = "madhan"
print(len(str)) # Output: 6 

# string methods

s = "hello world"
print(s.upper()) # Output: HELLO WORLD
print(s.lower()) # Output: hello world  
print(s.title()) # Output: Hello World
print(s.capitalize()) # Output: Hello world
print(s.replace("o", "0")) # Output: hell0 w0rld
print(s.split()) # Output: ['hello', 'world']
print(s.split("o")) # Output: ['hell', ' w', 'rld']

# string formatting

name = "madhan"
age = 24
print("My name is {} and I am {} years old.".format(name, age))  # Output: My name is madhan and I am 24 years old.
print(f"My name is {name} and I am {age} years old.")


# escape sequences
s = "Hello\nWorld"
print(s)  # Output: Hello       
print("Hello\nWorld")  # Output: Hello
print("Hello\tWorld")  # Output: Hello   World  


s =input()
s2= s.lower()
a = s2.count("a")
e = s2.count("e")   
i = s2.count("i")
o = s2.count("o")   
u = s2.count("u")

print(f"number of vowels in the string is {a+e+i+o+u}")


m=input("Enter the marks for Math: ")
p=input("Enter the marks for Physics: ")
c=input("Enter the marks for Chemistry: ")

total = int(m) + int(p) + int(c)
average = total / 3
percentage = (total / 300) * 100


if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C" 
print(f"Total marks: {total}")
print(f"Average marks: {average}")
print(f"Percentage: {percentage}")
print(f"Grade: {grade}")