# Task 1 — Number Analysis

# Create a program that:
# 1. Creates a list of numbers from 1 to 20.
# 2. Prints only even numbers.
# 3. Calculates the sum of all numbers.
# 4. Counts how many numbers are greater than 10.

numbers = list(range(1, 21))

for number in numbers:
    if number % 2 == 0:
        print(number)

numbers = list(range(1, 21))
print(sum(numbers)) # task 1.3

numbers = list(range(1, 21))
counter = 0

for x in numbers:
    if x > 10:
        counter += 1

print(counter)

# Task 2 — Multiplication Table

# Create a multiplication table for a number entered by the user.
# 1. Ask the user to enter a number.
# 2. Print its multiplication table from 1 to 10.
# 3. Use a for loop.

number = int(input("Write a number: "))

for multiplier in range(1, 11):
    result = number * multiplier
    print(f"{number} * {multiplier} = {result}")

# Task 3 — Password Checker

# Create a simple password checker using a while loop.
# 1. Set the correct password to "python123".
# 2. Ask the user to enter a password.
# 3. If the password is incorrect, ask again.
# 4. If the password is correct, print "Access granted!" and stop the loop.

access = "python123"
user_pss = input("Write a password: ")

while user_pss != access:
    user_pss = input("Write a password: ")

print("Access granted!")