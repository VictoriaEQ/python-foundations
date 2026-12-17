"""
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
"""

# Exercise 10

