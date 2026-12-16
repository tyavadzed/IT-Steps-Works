#Task 1: Write a program that takes an amount of money as input and calculates the number of bills and coins needed to make that amount using the largest denominations first. The program should output the number of each denomination used.
money = int(input("enter any amount of money: "))
money100 = money // 100
money50 = (money - money100 * 100) // 50
money10 = (money - money100 * 100 - money50 * 50) // 10
money5 = (money - money100 * 100 - money50 * 50 - money10 * 10) // 5
money2 = (money - money100 * 100 - money50 * 50 - money10 * 10 - money5 * 5) // 2
money1 = (money - money100 *100 - money50 * 50 - money10 * 10 - money2 * 2 - money5 * 5) // 1
print(f"{money100}*100$, {money50}*50$, {money10}*10$, {money5}*5$, {money2}*2$, {money1}*1$")