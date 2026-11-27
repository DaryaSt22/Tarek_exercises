# Write a program that asks the user for a password; if the password is "secret", print "Access
# granted"; otherwise, print "Access denied".

password = input("Enter password: ")

if password == "secret":
    print("Access granted")
else:
    print("Access denied")
