# ============================================================
# LESSON 1: PYTHON FUNDAMENTALS
#
# Topics:
# - Variables and data types
# - Type conversion
# - Mutable and immutable objects
# - References and object behavior
# - User input and output
# - F-strings
# ============================================================


# ============================================================
# TASK 1 — VARIABLES AND DATA TYPES
# ============================================================
#
# Task:
# Create five variables:
# 1. username — a string containing a username.
# 2. age — an integer representing age.
# 3. height — a floating-point number.
# 4. is_learning_python — a boolean value.
# 5. future_job — a None value.
#
# Print the value and data type of each variable.
# ============================================================

username = "Serhii"
age = 18
height = 171.5
is_learning_python = True
future_job = None

print(username)
print(age)
print(height)
print(is_learning_python)
print(future_job)

print(type(username))
print(type(age))
print(type(height))
print(type(is_learning_python))
print(type(future_job))


# ============================================================
# TASK 2 — TYPE CONVERSION
# ============================================================
#
# Task:
# You are given two variables:
#
# price = "49.99"
# quantity = "3"
#
# 1. Convert price to a float.
# 2. Convert quantity to an integer.
# 3. Calculate the total price.
# 4. Print the result.
# ============================================================

price = "49.99"
quantity = "3"

price = float(price)
quantity = int(quantity)

total = price * quantity # 149.97
print(total)


# ============================================================
# TASK 3 — MUTABLE AND IMMUTABLE OBJECTS
# ============================================================
#
# Task:
# Without running the code, predict the output:
#
# a = [1, 2, 3]
# b = a
#
# a.append(4)
#
# print(b)
#
# Explain why this output is produced.
# ============================================================

# wynik będzie [1, 2, 3, 4] bo listy są mutable


# ============================================================
# TASK 4 — FIND AND FIX THE ERROR
# ============================================================
#
# Task:
# Explain why the following code raises an error:
#
# age = "20"
# result = age + 5
#
# print(result)
#
# Fix the code so that the program correctly adds 5 to the age.
# ============================================================

# age = "20"
# result = age + 5

# print(result) dlaczego błąd? bo age w tym przypadku jest typu str, czyli jako tekst, a nie mozemy dodawac tekst do liczby

age = "20"
age = int(age)
result = age + 5

print(result) # 25


# ============================================================
# TASK 5 — KNOWLEDGE CHECK
# ============================================================


# ------------------------------------------------------------
# TASK A — LISTS AND REFERENCES
# ------------------------------------------------------------
#
# Task:
# Without running the code, predict the output:
#
# a = [10, 20]
# b = a
#
# b = b + [30]
#
# print(a)
# print(b)
#
# Explain why the two variables produce different results.
# ------------------------------------------------------------

#zadanie A:

# a = [10, 20]
# b = a

# b = b + [30]

# print(a)
# print(b)


# jaki bedzie wynik? 
# wynik bedzie a = [10, 20], b = [10, 20, 30], bo kiedy stosujemy + przy listach to tworzy sie nowa lista, a nie jest to odlowanie do starej.


# ------------------------------------------------------------
# TASK B — BOOLEAN TYPE CONVERSION
# ------------------------------------------------------------
#
# Task:
# Predict the output of each expression:
#
# 1. bool("")
# 2. bool("False")
# 3. bool(0)
# 4. bool(-1)
# 5. int(4.9)
#
# Explain why Python returns these values.
# ------------------------------------------------------------

#zadanie B:

print(bool("")) # False bo str jest pusty, co oznacza ze bedzie false
print(bool("False")) # True, bo str ma wartosc tekstu 'false'
print(bool(0)) # False, bo 0 oznacza false, 1 to true
print(bool(-1)) # True, bo wartosc nie zero
print(int(4.9)) # 5, bo zaokraglenie do najblizszej cyfry/liczby


# ------------------------------------------------------------
# TASK C — USER INPUT, INTEGER CONVERSION AND F-STRINGS
# ------------------------------------------------------------
#
# Task:
# Write a program that:
# 1. Asks the user for their name.
# 2. Asks the user for their age.
# 3. Converts the age to an integer.
# 4. Calculates how old the user will be in 5 years.
# 5. Prints a message using an f-string.
#
# Expected interaction:
#
# What is your name? Serhii
# How old are you? 18
# Hello, Serhii! In 5 years you will be 23.
# ------------------------------------------------------------

#zadanie C:

name = input("What is your name?")
age = int(input("How old are you?"))
age_in_five_years = age + 5

print(f"Hello, {name}! In 5 years you will be {age_in_five_years}.")
