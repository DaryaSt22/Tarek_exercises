# 61. Write code to ask the user for their name and then print "Hello, [name]!".
# name = __________________________
# print("Hello,", name)

# name = input("Enter your name: ")
# print("Hello,", name)

# 62. Write a for loop that prints all numbers from 1 to 10.
# for i in ___________________:
# print(i)
#
# for i in range(1,11):
#     print(i)

# 63. Write an if statement that prints "Adult" if age >= 18, else prints "Minor".
# if ___________________:
# print("Adult")
# else:
# print("Minor")

# age = int(input("Enter your age: "))
# if age >= 18:
#     print("Adult")
# else:
#     print("Minor")

# 64. Write a while loop that prints numbers 0, 1, 2, 3, 4.
# i = 0
# while ___________________:
# print(i)
# i += 1

# i = 0
# while i < 5:
#     print(i)
#     i += 1

# 65. Complete the ternary to assign status as "pass" if score >= 50 else "fail".
# score = int(input("Enter your score: "))
# status = "pass" if score >= 50 else "fail"

# 66. Write code to convert a string s to uppercase.
s = "s"
upper_s = s.upper()
print(upper_s)

# 67. Create a list numbers containing the values 1, 2, 3, 4, 5.
numbers = [1, 2, 3, 4, 5]

# 68. Write a conditional that checks if a number x is between 5 and 10 inclusive.
x = int(input())
if x > 5 and x < 10:
    print("In range")

# 69. Write a loop that runs exactly 5 times using while.
count = 0
while count <= 5:
    print("iteration", count)
    count += 1

# 70. Write an if statement that checks if variable finished is False.
finished = False
if not finished:
    print("Not finished yet")