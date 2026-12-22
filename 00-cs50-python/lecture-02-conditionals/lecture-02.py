# CS50 - Introduction to Programming with Python
# LECTURE 02 - Conditionals - Exercises

# Exercise 1 - IF
x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print("x is less than y")
if x > y:
    print("x is greater than y")
if x == y:
    print("x is equal to y")


# Exercise 2 - ELIF
x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
elif x == y:
    print("x is equal to y")


# Exercise 3 - ELSE
x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
else:
    print("x is equal to y")


# Exercise 4 - OR OPERATOR
x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y or x > y:
    print("x is not equal to y")
else:
    print("x is equal to y")


# Exercise 5 - NOT EQUAL/EQUAL - Operator
x = int(input("What's x? "))
y = int(input("What's y? "))

if x != y:
    print("x is not equal to y")
else:
    print("x is equal to y")


# Exercise 6 - EQUAL/NOT EQUAL - Operator
x = int(input("What's x? "))
y = int(input("What's y? "))

if x == y:
    print("x is equal to y")
else:
    print("x is not equal to y")


# Exercise 7 - AND OPERATOR
x = int(input("What's x? "))
y = int(input("What's y? "))

if x == y:
    print("x is equal to y")
else:
    print("x is not equal to y")


# Exercise 8 - AND OPERATOR
score = int(input("Score: "))

if score >= 90 and score <= 100:
    print("Grade: A")
elif score >= 80 and score < 90:
    print("Grade: B")
elif score >= 70 and score < 80:
    print("Grade: C")
elif score >= 60 and score < 70:
    print("Grade: D")
else:
    print("Grade: F")


# Exercise 9
score = int(input("Score: "))

if 90 <= score <= 100:
    print("Grade: A")
elif 80 <= score < 90:
    print("Grade: B")
elif 70 <= score < 80:
    print("Grade: C")
elif 60 <= score < 70:
    print("Grade: D")
else:
    print("Grade: F")


# Exercise 10
score = int(input("Score: "))

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")


# Exercise 11 - PARITY
x = int(input("What's x? "))

if x % 2 == 0:
    print("Even")
else:
    print("Odd")


# Exercise 12 - PARITY
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

main()


# Exercise 13 - PYTHONIC CODE DESIGN
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    return True if n % 2 == 0 else False

main()


# Exercise 14 - PYTHONIC CODE DESIGN
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    return n % 2 == 0

main()


# Exercise 15 - MATCH STATEMENT
name = input("What's your name? ")

"""
Version 1
if name == "Harry Potter" or name == "Hermione Granger" or name == "Ron Weasley":
    print("Gryffindor")
elif name == "Draco Malfoy":
    print("Slytherin")
else:
    print("Who?")

Version 2
match name:
    case "Harry Potter":
        print("Gryffindor")
    case "Hermione Granger":
        print("Gryffindor")
    case "Ron Weasly":
            print("Gryffindor")
    case "Draco Malfoy":
            print("Slytherin")
    case _:
        print("Who?")"""

# Version 3
match name:
    case "Harry Potter" | "Hermione Granger" | "Ron Weasley":
        print("Gryffindor")
    case "Draco Malfoy":
            print("Slytherin")
    case _:
        print("Who?")