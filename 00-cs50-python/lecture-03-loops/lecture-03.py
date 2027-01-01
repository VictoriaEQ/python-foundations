# CS50 - Introduction to Programming with Python
# LECTURE 03 - Loops - Exercises

# Exercise 1 - WHILE - DO NOT EXECUTE THIS EXERCISE
i = 3

while i != 0:
    print("Meow")


# Exercise 2 - WHILE - Counting down
i = 3

while i != 0:
    print("Meow")
    i = i - 1


# Exercise 3 - WHILE - Counting up
i = 1

while i <= 3:
    print("Meow")
    i = i + 1       # Execution > right to left


# Exercise 4 - WHILE - Counting from 0 (convention)
i = 0

while i < 3:
    print("Meow")
    i += 1      # Incrementation syntax (convention) - Instead of i = i + 1


# Exercise 5 - FOR & LISTS
for i in [0, 1, 2]:
    print("Meow")


# Exercise 6 - FOR + RANGE FUNCTION
for i in range (3):       # Output: 0, 1, 2
    print(i)


# Exercise 7 - FOR + RANGE FUNCTION
for i in range (3):       # Output: Meow, Meow, Meow
    print("Meow")


# Exercise 8 - PYTHONIC UNDERSCORE VARIABLE
for _ in range(3):
    print("Meow")


# Exercise 9 - PYTHONIC PRACTICES
# print("Meow" * 3)             Output: MeowMeowMeow
print("Meow\n" * 3)           # Output: Meow Meow Meow (three separate lines, followed by a trailing newline at the end)
print("Meow\n" * 3, end="")   # Output: Meow Meow Meow (only three separate lines, no space after the last line printed)


# Exercise 10 - VALIDATING USER INPUT IN A WHILE LOOP
"""
n = int(input("What's n? "))
if n < 0:
    n = int(input("What's n? "))
    if n < 0:
        n = int(input("What's n? "))
        ......
"""

# Exercise 11 - VALIDATING USER INPUT IN A WHILE LOOP
while True:
    n = int(input("What's n? "))
    if n < 0:
        continue
    else:
        break


# Exercise 12 - VALIDATING USER INPUT IN A WHILE LOOP + ITERATION (FOR)
while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("Meow")


# Exercise 13 - USE OF FUNCTIONS AND RETURN IN LOOPS
def main():
    meow(3)

def meow(n):
    for _ in range(n):
        print("Meow")

main()


# Exercise 14 - USE OF FUNCTIONS AND RETURN IN LOOPS
def main():
    number = get_number()
    meow(number)

# Option 1 - get_number()
def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            break
    return n

"""
# Option 2 - get_number()
def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n
"""

def meow(n):
    for _ in range(n):
        print("Meow")

main()


# Exercise 15 - LISTS
students = ["Student A", "Student B", "Student C"]

print (students[0])
print (students[1])
print (students[2])


# Exercise 16 - LISTS
students = ["Student A", "Student B", "Student C"]

for student in students:
    print(student)


# Exercise 17 - LEN FUNCTION
students = ["Student A", "Student B", "Student C"]

for i in range(len(students)):
    print(students[i])


# Exercise 18 - LEN FUNCTION
students = ["Student A", "Student B", "Student C"]

for i in range(len(students)):
    print(i + 1, students[i])


# Exercise 19 - DICTIONARIES
students = {
    "Student 1": "Class 1",
    "Student 2": "Class 2",
    "Student 3": "Class 3"
}

print(students["Student 1"])        # Output: Class 1
print(students["Student 2"])        # Output: Class 2
print(students["Student 3"])        # Output: Class 3


# Exercise 20 - FOR LOOP + DICTIONARY - Iterating over dictionaries
students = {
    "Student 1": "Class 1",
    "Student 2": "Class 2",
    "Student 3": "Class 3"
}

for student in students:
    print(student)                  # Output: Only the keys (students) will be printed.


# Exercise 21 - FOR LOOP + DICTIONARY - Iterating over dictionaries
students = {
    "Student 1": "Class 1",
    "Student 2": "Class 2",
    "Student 3": "Class 3"
}

for student in students:
    print(student, students[student], sep=", ")

"""
Output
Student 1, Class 1
Student 2, Class 2
Student 3, Class 3
"""


# Exercise 22 - LISTS OF DICTIONARIES + NONE
students = [        # List
    {"name": "Student 1", "class": "Class 1", "schedule":"Morning"},      # Dictionary 1
    {"name": "Student 2", "class": "Class 2", "schedule":"Afternoon"},    # Dictionary 2
    {"name": "Student 3", "class": "Class 3", "schedule":"Night"},        # Dictionary 3
    {"name": "Student 4", "class": "Class 4", "schedule": None},          # Dictionary 4
]

for student in students:
    print(student["name"])

"""
Output
Student 1
Student 2
Student 3
Student 4
"""


# Exercise 23 - LISTS OF DICTIONARIES + NONE
students = [        # List
    {"name": "Student 1", "class": "Class 1", "schedule":"Morning"},      # Dictionary 1
    {"name": "Student 2", "class": "Class 2", "schedule":"Afternoon"},    # Dictionary 2
    {"name": "Student 3", "class": "Class 3", "schedule":"Night"},        # Dictionary 3
    {"name": "Student 4", "class": "Class 4", "schedule": None},          # Dictionary 4
]

for student in students:
    print(student["name"], student["class"], student["schedule"], sep=", ")

"""
Output
Student 1, Class 1, Morning
Student 2, Class 2, Afternoon
Student 3, Class 3, Night
Student 4, Class 4, None
"""