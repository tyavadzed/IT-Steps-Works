number = int(input("Enter the number: "))
factorial = 1
for i in range(1, number + 1):
    factorial *= i
print(f"The factorial is {factorial}")


import random

from sympy import python

random_number = random.randint(1, 100)
lives = 5

print("Guess the number between 1 and 100!")

while lives > 0:
    guess = int(input("Enter your number: "))

    if guess == random_number:
        print("You won!")
        break

    elif guess < random_number:
        print("The random number is higher!")

    else:
        print("The random number is lower!")

    lives -= 1
    print("Lives left:", lives)

if lives == 0:
    print("You lost!")
    print("The correct number was:", random_number)
    
payment = 50
total = 0

print("Amount due:", payment)

while total < payment:
    money = int(input("Insert coin (5, 10, 20): "))

    if money == 5 or money == 10 or money == 20:
        total += money

        if total < payment:
            print("Amount due:", payment - total)

    else:
        print("Invalid coin! Insert 5, 10 or 20 GEL.")

change = total - payment

print("Payment completed!")

if change > 0:
    print("Your change:", change, "GEL")
else:
    print("No change.")
