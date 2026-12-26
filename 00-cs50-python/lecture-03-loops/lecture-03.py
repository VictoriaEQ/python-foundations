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