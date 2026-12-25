# ======    Task 1 List Operations    ===========

# Create a list containing five numbers. Perform the following operations:
# 1. Add a new number to the end of the list.
# 2. Insert a number at index 1.
# 3. Remove one element by its value.
# 4. Sort the list in ascending order.
# 5. Print the final list.

numbers = [1, 2, 5, 8, 23]
print(numbers)

numbers.append(42)
print(numbers)

numbers.insert(1, 7)
print(numbers)

numbers.remove(5)
print(numbers)

numbers.sort()
print(numbers)

print(numbers)


# Task 2
# =======    List Slicing     ===========

# Given the following list:
# numbers = [10, 20, 30, 40, 50, 60, 70, 80]


# Print:
# 1. The first three elements.
# 2. The last three elements.
# 3. Every second element.
# 4. The list in reverse order.
# 5. Elements from index 2 to index 5 (excluding index 5).

numbers = [10, 20, 30, 40, 50, 60, 70, 80]
print(numbers[:3])

print(numbers[-3:])

print(numbers[::2])

print(numbers[::-1])

print(numbers[2:5])


# Task 3
# =======    Tuples     ===========

# Create a tuple containing your name, age, and city.
# 1. Print each element separately.
# 2. Print the length of the tuple.
# 3. Try to change the age element.
# 4. Observe the error and explain why it happens.

bio = ("Mark", 22, "Oslo")

print(bio[0])
print(bio[1])
print(bio[2])

print(len(bio))

# bio[1] = "19" # 'tuple' object does not support item assignment


# Task 4
# =======    Sets     ===========
# You are given two sets:
# set_a = {1, 2, 3, 4, 5}
# set_b = {4, 5, 6, 7, 8}


# Find:
# 1. All unique elements from both sets.
# 2. Elements that exist in both sets.
# 3. Elements that exist in set_a but not in set_b.
# 4. Add the number 10 to set_a.
# 5. Remove the number 3 from set_a.

set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print(set_a.union(set_b))

print(set_a.intersection(set_b))

print(set_a.difference(set_b))

set_a.add(10)
print(set_a)

set_a.remove(3)
print(set_a)


# Task 5
# =======    Dictionaries     ===========

# Create a dictionary representing a user with the following information:
# - name
# - age
# - city
# - email
# Perform the following operations:
# 1. Print the user's name.
# 2. Change the user's age.
# 3. Add a new key called is_active with the value True.
# 4. Use get() to retrieve a key that does not exist.
# 5. Print all dictionary keys and values.

biography = {
    "name": "Mark",
    "age": 43,
    "city": "Lviv",
    "email": "zuckerberg@gmail.com",
}

print(biography["name"])

biography["age"] = 40
print(biography["age"])

biography["is_active"] = True
print(biography)

print(biography.get("phone")) # None
print(biography.get("phone", "Not provided")) # Not provided

for key, value in biography.items():
    print(key, ":", value)

# Task 6
# =======    Practical Challenge: Student Management     ===========

# Create a small student management program using Python data structures.

# Your program should:
# 1. Store information about three students in a dictionary.
# 2. Each student must have a name, age, and a list of grades.
# 3. Print the name of each student.
# 4. Calculate and print the average grade for each student.
# 5. Find the student with the highest average grade.
# Example data structure:

# students = {
#     "student_1": {
#         "name": "Alex",
#         "age": 20,
#         "grades": [85, 90, 78]
#     }
# }

students = {
    "student_1": {
        "name": "Alex",
        "age": 20,
        "grades": [85, 90, 70]
    },
    "student_2": {
        "name": "John",
        "age": 22,
        "grades": [90, 95, 88]
    },
    "student_3": {
        "name": "Maria",
        "age": 19,
        "grades": [75, 80, 85]
    }
}

highest_average = 0
best_student = ""

for student_id, student_info in students.items():
    grades = student_info["grades"]
    average = sum(grades) / len(grades)

    # check whether the current average is higher
    if average > highest_average:
        highest_average = average
        best_student = student_info["name"]

    print(f"Student: {student_info['name']}")
    print(f"Average grade: {average:.2f}")
    print()

print(f"Best student: {best_student}")
print(f"Highest average grade: {highest_average:.2f}")