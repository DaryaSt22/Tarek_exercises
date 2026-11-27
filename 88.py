# Write a program that asks the user for a number and prints its factorial (using a loop).
# (Assume small number.)
# n! = 1 * n

number = int(input())

if number > 0:
    number = number * (number - 1)
    print(number)
elif number < 0:
    print("Only positive number")
