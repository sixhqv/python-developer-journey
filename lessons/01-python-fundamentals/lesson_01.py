#Zadanie nr 1, zmienne, typy danych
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

#Zadanie nr 2
price = "49.99"
quantity = "3"

price = float(price)
quantity = int(quantity)

total = price * quantity # 149.97
print(total)

#Zadanie nr 3

# wynik będzie [1, 2, 3, 4] bo listy są mutable

#Zadanie nr 4

# age = "20"
# result = age + 5

# print(result) dlaczego błąd? bo age w tym przypadku jest typu str, czyli jako tekst, a nie mozemy dodawac tekst do liczby

age = "20"
age = int(age)
result = age + 5

print(result) # 25

#zadanie nr 5

#zadanie A:

# a = [10, 20]
# b = a

# b = b + [30]

# print(a)
# print(b)


# jaki bedzie wynik? 
# wynik bedzie a = [10, 20], b = [10, 20, 30], bo kiedy stosujemy + przy listach to tworzy sie nowa lista, a nie jest to odlowanie do starej.

#zadanie B:

print(bool("")) # False bo str jest pusty, co oznacza ze bedzie false
print(bool("False")) # True, bo str ma wartosc tekstu 'false'
print(bool(0)) # False, bo 0 oznacza false, 1 to true
print(bool(-1)) # True, bo wartosc nie zero
print(int(4.9)) # 4, bo int odrzuca liczby po przecinku / kropce

#zadanie C:

name = input("What is your name?")
age = int(input("How old are you?"))
age_in_five_years = age + 5

print(f"Hello, {name}! In 5 years you will be {age_in_five_years}.")
