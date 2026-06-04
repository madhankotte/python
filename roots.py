# a,b,c

a = int(input("give a: "))
b = int(input("give b: "))
c = int(input("give c: "))

root1 = (-b + ((b**2) - (4*a*c))**0.5) / (2*a)
root2 = (-b - ((b**2) - (4*a*c))**0.5) / (2*a)

print(f"The roots are: {root1} and {root2}")  # Output: The roots are: 2.0 and 3.0 (if user inputs a=1, b=-5, c=6)