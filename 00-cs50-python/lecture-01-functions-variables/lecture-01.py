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
print(f"Hello, {name}")