sentence = "Python is an interesting programming language"

print(len(sentence))
print(sentence[:10])
print(sentence[-10:])

sentence2 = sentence.replace("interesting", "powerful")

print(sentence2.upper())
print(sentence2.lower())

name = input("Name: ")
surname = input("Surname: ")
age = input("Age: ")
city = input("City: ")
favorite_language = input("Favorite programming language: ")
hobby = input("Hobby: ")

print()
print("Name:", name, surname)
print("Age:", age)
print("City:", city)
print("Favorite programming language:", favorite_language)
print("Hobby:", hobby)