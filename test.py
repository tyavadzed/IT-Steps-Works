# Task 1: Print your name, age, and a message indicating the end of the program.
# print("დავით ტყავაძე")
# print(16)
# print("პროგრამის დასრულება")


# Task 2/1: Calculate the length of the hypotenuse of a right-angled triangle given the lengths of the two legs.
while True:
    try:
        TriangleA = int(input("The lengths of the legs of a right-angled triangle A: "))
        TriangleB = int(input("The lengths of the legs of a right-angled triangle B: "))
        TriangleC = (TriangleA ** 2 + TriangleB ** 2) ** 0.5
        print(f"The length of the hypotenuse of a right-angled triangle is: {round(TriangleC, 2)}")
        break
    except ValueError:
        print("Please enter an integer.")

# Task 2/2: Convert seconds into hours, minutes, and seconds.

Seconds = int(input("Enter the number of seconds: "))
Minutes = Seconds // 60
Clock = Minutes // 60
print(f"{Clock} hours, {Minutes % 60} minutes, and {Seconds % 60} seconds.")