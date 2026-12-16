Lecture 01 - Notes - Functions & Variables
Topics covered

- Setting up the environment (VS Code & CLI)
- Hello, World! and the print() function
- Bugs & debugging syntax errors
- Interactivity with the input() function
- Variables and assignment
- Comments and pseudo-code
- String operations and concatenation
- Print parameters (sep and end)
- String formatting, F-strings, and string methods

SETTING UP THE ENVIRONMENT (VS CODE & CLI)
Command code hello.py opens a new file in VS Code.

Python is not only a language in which code is going to be written, but it's also a program, otherwise known as an interpreter, that has to be installed on the PC/server/cloud environment. Then, that program can be run by passing the name of the file as input, like in the example python hello.py, using the terminal.

That interpreter handles the process of reading the code from top to bottom, left to right, and translating it into instructions that the computer can understand.

FUNCTION

It's an action or a verb that allows us to do something in the program. Programming languages come with a predetermined set of functions.

In the example print("hello world"), the function is print().

PARAMETERS & ARGUMENTS
When talking about what you can pass to a function and what those inputs are called, those are parameters. When you actually use the function and pass values inside those parentheses, those inputs or values are arguments.

Parameters and arguments are effectively related concepts, but the terms are used when looking at the function from different perspectives:

- PARAMETER (The Definition): The placeholder variable listed inside the parentheses when defining a function. It represents the input that the function expects.
- ARGUMENT (The Call): The actual value passed inside the parentheses when calling (using) the function.

Quick Example:
'name' is a PARAMETER (defined with the function)
def greet(name):
    print("Hello, " + name)

"Alex" is an ARGUMENT (passed when calling the function)
greet("Alex")

An easy memory trick is: Parameter = Placeholder, Argument = Actual value.

RETURN VALUES

If functions can be thought of as actions or verbs, it's also important to understand return values, especially when using variables.

A return value is the result that a function gives back after it executes. This value can be stored in a variable and reused later in the program.

VARIABLES

A variable is created in the computer's memory and stores a value.

A variable is a container for a value (number, string, image, video) inside the program. It allows us to store input in a variable so it can be reused later.

OPERATORS

- SINGLE EQUAL SIGN (=): It's the assignment operator. It assigns, from right to left, the value returned by the expression on the right to the variable on the left. The equal sign copies the return value of the function on the right into the variable on the left.
- PLUS SIGN (+): It's used for additions of numbers and for concatenation of strings.
  PSEUDOCODE

Allows us to outline the program in advance, even before writing actual code.

It structures the developer's to-do list, especially when there's no clear idea of how to write the code yet. It breaks a bigger program down into small, bite-sized tasks.

COMMENTS

Use # to explain why a line of code works or to leave notes for developers.

Use """...""" docstrings to document what a function, class, or module does, its inputs, and its outputs.

TYPES OF DATA

- STR: Sequences of text (strings).

PRINT PARAMETERS (sep AND end)

ANALYSIS - From the official documentation:

docs.python.org/3/builtins/functions.html#print

The syntax of the print() function is:
print(*objects, sep=' ', end='\n', file=None, flush=False)

- Parameter 1 - *objects: The print function can take any number of objects. These are the values that will be printed.
- Parameter 2 - sep=' ': Separator. Defines what is printed between multiple objects. The default value is a single space.
- Parameter 3 - end='\n': Defines what is printed at the end of the output. The default value is \n, which means new line. It's a way of indicating to the PC to move the cursor to the next line, creating a new line of text.
  POSITIONAL PARAMETERS

Values that are passed to print() according to their position. The first object passed to print() gets printed first, the second one gets printed next, and so forth.

Example:
print("Hello", "world")

Output:
Hello world

NAMED PARAMETERS

Like sep or end. They are optional because they have default values, but they can also be explicitly passed to the print() statement by using their names.

- sep changes the separator between objects.
- end changes what happens at the end of the printed output.

Examples:
print("Hello", "world", sep="-")

Output:
Hello-world

print("Hello", end=" ")
print("world")

Output:
Hello world

In the second example, end=" " replaces the default newline character with a space. Therefore, the second print() continues on the same line.

STRING FORMATTING, F-STRINGS AND STRING METHODS

STRING FORMATTING

String formatting allows us to insert variables and values into strings, making it easier to create dynamic text.

Instead of concatenating multiple strings and variables using the + operator, we can use formatting to combine them in a more readable way.

F-STRINGS (FORMATTED STRING LITERALS)

F-strings allow us to insert variables and expressions directly inside a string.

They are created by placing the letter f before the opening quotation mark and using curly braces {} around the variables or expressions that we want to insert.

Example:
name = input("What's your name? ")
print(f"Hello, {name}")

The expression inside {} is evaluated, and its resulting value is inserted into the string.

We can also include expressions:
age = 25print(f"Next year, you will be {age + 1}")


Output:
Next year, you will be 26

F-strings make strings easier to read and maintain, especially when working with multiple variables.

STRING METHODS

Python provides built-in methods to manipulate and reformat strings.

A string method is called using dot notation after the string or string variable:

string.method()

Some commonly used string methods:
- .strip() → Removes whitespace from the beginning and end of a string.
- .lstrip() → Removes whitespace from the beginning (left side) of a string.
- .rstrip() → Removes whitespace from the end (right side) of a string.
- .lower() → Converts all characters to lowercase.
- .upper() → Converts all characters to uppercase.
- .title() → Converts the first character of each word to uppercase.
- .capitalize() → Converts the first character of the string to uppercase and the remaining characters to lowercase.
- .replace(old, new) → Replaces occurrences of a substring with another substring.
- .split() → Splits a string into a list of substrings. By default, it separates the string at whitespace.
- .find() → Returns the index of the first occurrence of a specified substring. Returns -1 if it isn't found.
Example:
name = "  aLeX smIth  "print(name.strip())print(name.lower())print(name.upper())print(name.title())


Output:
aLeX smIth
  alex smith  
  ALEX SMITH  
  Alex Smith


IMPORTANT: Strings are immutable in Python. This means that string methods do not modify the original string; they return a new string with the requested changes.

Example:
name = "alex"name.upper()print(name)


Output:
alex


The original variable still contains "alex" because the returned value from .upper() wasn't assigned to it.

To store the modified string:
name = "alex"name = name.upper()print(name)


Output:
ALEX


OFFICIAL DOCUMENTATION - STRING METHODS

docs.python.org/3/builtins/stdtypes.html#string-methods



**ion:** Put `print("START")`
