# CS50 - Introduction to Programming with Python
# LECTURE 01 - Functions and Variables - Exercises

# Exercise 1
print("Hello World!")


# Exercise 2
# Ask user for their name
name = input("What's your name? ")

# Say hello to user
print("Hello, ", end="")
print(name)


# Exercise 3
name = input("What's your name? ")
print(f"Hello, {name}")


# Exercise 4
name = input("What's your name? ")

# Remove whitespace from str
# In this context, the function .strip() is called a method.
# = will copy the value from the right to the left and will update the value inside the 'name' variable.
name = name.strip()

# Capitalize user's name
# Only capitalizes the first letter of the first name given
name = name.capitalize()
print(f"Hello, {name}")


# Exercise 5
name = input("What's your name? ")
name = name.strip()

# Capitalize user's names/last name
name = name.title()
print(f"Hello, {name}")


# Exercise 6
name = input("What's your name? ")

# Right side of the equal sign means: "Get the value of the name variable, strip off the white space on the left and the right". The value that it's going to return will title case it and will go through every word in that resulting string and fix the first letter of the first word, the first letter of the second word and so forth and then will be stored in the 'name' variable.
name = name.strip().title()
print(f"hello, {name}")


# Exercise 7
name = input("What's your name? ").strip().title()
print(f"hello, {name}")


# Exercise 8
name = input("What's your name? ").strip().title()

# Split user's name into first name and last name
name.split(" ")
print(f"hello, {name}")


# Exercise 9
name = input("What's your name? ").strip().title()

# Split user's name into first name and last name
first, last = name.split(" ")
print(f"hello, {first}")


# Exercise 10 - Calculator
x = 1
y = 2

z = x + y
print(z)


# Exercise 11 - Calculator
x = input("What's x? ")
y = input("What's y? ")

z = x + y   # 1 + 2
print(z)    # 12


# Exercise 12 - Integer
x = input("What's x? ")
y = input("What's y? ")

z = int(x) + int(y)
print(z)


# Exercise 13 - Integer - Nesting of functions
x = int(input("What's x? "))
y = int(input("What's y? "))

print(x + y)


# Exercise 14 - Float and round()
x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x + y)

print(f"{z:,}")


# Exercise 15 - Float and division
x = float(input("What's x? "))
y = float(input("What's y? "))

# z = round(x / y, 2)     First parameter is the division and the second parameter is 2.
# print(z)

z = x / y
print(f"{z:.2f}")


# Exercise 16 - Functions
def hello(to):
    print("Hello,", to)

name = input("What's your name? ")
hello(name)


# Exercise 17 - Functions
def hello(to="World"):
    print("Hello,", to)

hello()
name = input("What's your name? ")
hello(name)


# Exercise 18 - Functions
def main():
    name = input("What's your name? ")
    hello(name)

def hello(to="world"):
    print("Hello,", to)

main()


# Exercise 19 - Returning values from functions
def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))

def square(n):
    return n * n    # Other options: 1) n ** 2 - 2) return pow(n,2)

main()