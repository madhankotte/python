print("hello madhan")  # Output: hello madhan


num_int = int(5.7)  # Converts the float 5.7 to the integer 5
print(num_int)  # Output: 5

num_float = float("3.14")  # Converts the string "3.14" to the float 3.14
print(num_float)  # Output: 3.14

message = str(42)  # Converts the integer 42 to the string "42"
print(message)  # Output: 42

is_True = bool(1)  # Converts the integer 1 to the boolean True
is_False = bool(0)  # Converts the integer 0 to the boolean False
print(is_True)   # Output: True
print(is_False)  # Output: False


chr_a= 'A'  # A string containing a single character 'A'
ascii_value = ord(chr_a)  # Converts the character 'A' to its ASCII value 65
print(ascii_value)  # Output: 65


chr_b = "B"  # Converts the ASCII value 66 to its corresponding character 'B'
ascii_value = ord(chr_b)  # Converts the character 'B' to its ASCII value 66
print(ascii_value)  # Output: 66

ascii_value=65
character = chr(ascii_value)  # Converts the ASCII value 65 back to the character 'A'
print(character)  # Output: A

ascii_value = 66
character = chr(ascii_value)  # Converts the ASCII value 66 back to the character 'B'
print(character)  # Output: B   

a=10
b=20
madhan=a+b
print(madhan)  # Output: 30

a=10
b=5
madhan=a-b
print(madhan)  # Output: 5

a=10
b=5
madhan=a*b
print(madhan)  # Output: 50

a=10
b=5
madhan=a/b
print(madhan)  # Output: 2.0

m=10
n=3
madhan=m%n
print(madhan)  # Output: 1

m=10
n=3
madhan=m//n
print(madhan)  # Output: 3

m=2
n=3
madhan=m**n
print(madhan)  # Output: 8

x = 10
print(f"value: {x}")  # Output: value: 10


a=10
b=20
a += b  # Equivalent to a = a + b
print(a)  # Output: 30

a=10
b=5
a -= b  # Equivalent to a = a - b
print(a)  # Output: 5

a = 10
b = 10
c= a== b  # Checks if a is equal to b, returns True
print(c)  # Output: True


a=10
b=5
c= a != b  # Checks if a is not equal to b, returns True

print(c)  # Output: True    

A = True
B = False

print(A and B)  # Output: False
print(A or B)   # Output: True
print(not A)    # Output: False

M= (1, 2, 3)  # A tuple containing the values 1, 2, and 3
print(1 in M)  # Output: True
print(4 in M)  # Output: False  

a= "madhan"  # A string containing the value "madhan"
age= 25  # An integer representing the age
b= "anil"  # A string containing the value "anil"
age = 30  # An integer representing the age
c=(a >= b ) # Compares the strings a and b lexicographically, returns True if a is greater than or equal to b   
print(c)  # Output: True


ascii =("d")  # A set containing the value 'd'
print(ascii)  # Output: {'d'