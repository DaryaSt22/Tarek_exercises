# 71. Program: Adds two numbers entered by the user
# Lines:
# A. print("Sum =", a + b)
# B. a = int(input("Enter first number: "))
# C. b = int(input("Enter second number: "))
# D. (empty)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum =", a + b)

# 72. Program: Prints numbers 10 to 1 using a while loop
# A. i = 10
# B. while i >= 1:
# C. print(i)
# D. i -= 1

i = 10
while i >= 1:
    print(i)
    i -= 1

# 73. Program: Checks if a number is positive, negative, or zero
# Lines:
# A. elif num < 0:
# B. num = int(input("Enter a number: "))
# C. print("Negative")
# D. if num > 0:
# E. print("Positive")
# F. else:
# G. print("Zero")

num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# 74. Program: Prints even numbers from 0 to 10 using for
# A. if i % 2 == 0:
# B. for i in range(11):
# C. print(i)

for i in range(11):
    if i % 2 == 0:
        print(i)

# 75. Program: Asks user for age and prints if they can vote (age >= 18)
# Lines:
# A. age = int(input("Age: "))
# B. print("You can vote")
# C. if age >= 18:

age = int(input("Age: "))
if age >= 18:
    print("You can vote")

# 76. Program: Guessing game (infinite loop until guess equals secret)
# Lines:
# A. secret = 7
# B. guess = int(input("Guess: "))
# C. if guess == secret:
# D. print("Correct!")
# E. break
# F. while True:

secret = 7
while True:
    guess = int(input("Guess: "))
    if guess == secret:
        print("Correct!")
        break

# 77. Program: Prints "Hello" 3 times using a for loop
# A. for i in range(3):
# B. print("Hello")

for i in range(3):
    print("Hello")

# 78. Program: Converts Celsius to Fahrenheit
# A. fahrenheit = celsius * 9/5 + 32
# B. celsius = float(input("Enter Celsius: "))
# C. print("Fahrenheit:", fahrenheit)

celsius = float(input("Enter Celsius: "))
fahrenheit = celsius * 9/5 + 32
print("Fahrenheit:", fahrenheit)

# 79. Program: Prints the length of a string
# A. s = input("Enter a string: ")
# B. print(len(s))

s = input("Enter a string: ")
print(len(s))

# 80. Program: Checks if a number is even or odd
# Lines:
# A. if num % 2 == 0:
# B. print("Even")
# C. num = int(input("Enter number: "))
# D. else:
# E. print("Odd")

num = int(input("Enter number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 71: B, C, A
# 72: A, B, C, D
# 73: B, D, E, A, C, F, G
# 74: B, A, C
# 75: A, C, B
# 76: A, F, B, C, D, E
# 77: A, B
# 78: B, A, C
# 79: A, B
# 80: C, A, B, D, E