weather ="sunny"

if weather == "sunny":
    print("you can play outside")  # Output: you can play outside
    print(" Have fun")  # Output: Have fun
elif weather == "rainy":
    print("you should take an umbrella")  # Output: you should take an umbrella
    print(" Have fun")  # Output: Have fun
else:
    print("robot")  # Output: you should stay inside

print("code ended here!!!")  # Output: code is end


weather = "sowmy"
time_of_day = "night"

if weather == "sunny":
    print("you can play outside")  # Output: you can play outside
elif weather == "rainy":
    print("you should take an umbrella")  # Output: you should take an umbrella
elif weather == "sowmy" and time_of_day == "night":
    print("you should sleep")  # Output: you should sleep
else:
    print("robot")  # Output: you should stay inside

print("code ended here!!!")  # Output: code is end


number1 = int(input("Enter a number: "))
number2 = int(input("Enter another number: "))
operation = input("Enter an operation (+, -, *, /): ")

if operation == "+":
    result = number1 + number2
    print("The result is:", result)  # Output: The result is: 15 (if user inputs 5, 10, and +)
elif operation == "-":
    result = number1 - number2
    print("The result is:", result)
elif operation == "*":
    result = number1 * number2
    print("The result is:", result)
elif operation == "/":
    result = number1 / number2
    print("The result is:", result)
else:
    print("Invalid operation")