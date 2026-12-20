from cairo import Operator


kg = int(input("How many kilos do you weigh?"))
Height = float(input("How tall are you?"))

BMI = kg / (Height * Height)
print(f"Your BMI is: {BMI}")

if BMI < 19:
    print("You are underweight.")
elif 19 <= BMI < 25:
    print("You have a normal weight.")
else:
    print("You are overweight.")


number = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
Operator = input("Enter the operator (+, -, *, /): ")

if Operator == "+":
    result = number + number2
elif Operator == "-":
    result = number - number2
elif Operator == "*":
    result = number * number2
elif Operator == "/":
    result = number / number2

print(f"The result is: {result}")

def LargeNumber():
    number = int(input("Enter the first number: "))
    number2 = int(input("Enter the second number: "))
    number3 = int(input("Enter the third number: "))

    if number == number2 or number == number3 or number2 == number3:
        print("Print distinct numbers")
        LargeNumber()
    else:
        if number > number2 and number > number3:
            print(f"The largest number is: {number}")
        elif number2 > number and number2 > number3:
            print(f"The largest number is: {number2}")
        else:
            print(f"The largest number is: {number3}")
            
LargeNumber()