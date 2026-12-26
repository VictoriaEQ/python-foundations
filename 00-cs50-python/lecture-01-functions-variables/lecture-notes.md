CS50 - Introduction to Programming with Python
LECTURE 01 - Functions and Variables - Notes

Lecture 01 - Notes - Functions & Variables
Topics covered

(First session)

- Setting up the environment (VS Code & CLI)
- Hello, World! and the print() function
- Bugs & debugging syntax errors
- Interactivity with the input() function
- Variables and assignment
- Comments and pseudo-code
- String operations and concatenation
- Print parameters (sep and end)
- String formatting, F-strings, and string methods

(Second session)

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

You can assign values to variables and change the value of the variables by using the assignment operator.
A method is a function thats built into a type of value like these funtions are or on f strings.

first, last = name.split(" ")
In Python we can actually assign both of those values from that sequence at once to some variable.From right to left will have the effect of putting the first such value in the first variable, the second such value in the second variable.

DATA TYPES: INTEGERS AND BASIC ARITHMETIC

INTEGERS = INT
It's a number between all the way toward positive or negative infinity (..., -2, -1, 0, 1, 2, ...) but there's no decimal point in an integer.

The basic arithmetic operators are:

+ → addition

- → subtraction

* → multiplication
  / → division
  % → module operator that allows to take the remainder after diving one number by another

When the user types a number whe input is used, the code inmmediatly coverts it into str (because that's what input does).
On the other hand, int is not only a type of data but it's also a function. And it's a function that if you pass in input like a string so long as that string looks like a number it will convertir into an actual number that you can actually performan mathemtics on instead.

NESTING FUNCTIONS
x = int(input("What's x? "))
you can Nest function so to speak you can put one
1:13:361 hour, 13 minutes, 36 secondsfunction call that is the use of a function inside of the use of another function so that the return value of the
1:13:431 hour, 13 minutes, 43 secondsinner function becomes the argument to or the input to the outer function
Python will look what's inside of the parehtesis first, it's going to get the answer and then it's going to pass the return value to the outermost function.

One thing to note it's to prioritze readability and simplicity in the code it's important.

DATA TYPES: FLOATS AND THE ROUND() FUNCTION
A float is a number with a decimal point properly called a floating point value, that can be think as the decimal.

The round() function takes an input a number and then rounds it for us to the nearest integer.
round(number[, ndigits]) → In this case, the function only allows one number only and it's required. The square brakets indicate that what's inside is optional. In this case, the number inside the [] will indicate precisely the number of digits that you want the round function to round to.
https://docs.python.org/3/builtins/functions.html#round

print(f"{z:,}") → In Python f-strings, the :, formats a number by adding commas as thousands separators.
: signals the start of a format specification.
, tells Python to group digits into thousands using a comma.
This works on integers and floats (e.g., 12345.67 becomes 12,345.67). If z is a string, Python will raise a ValueError.

It's worth noted that floats cannot represent numbers inifinitely precisely in a nutshell because computers only have so much memory they only have a finite amount of memory.

print(f"{z:.2f}") → This is the way to specify using an f string to specify how many digits you want to print.

FUNCTIONS
Functions allow to create code that could be invoque in diferent parts of the code anytime it's needed. They are also useful to not repeat yourself again and again.

DEFINING CUSTOM FUNCTIONS WITH DEF
DEF = DEFINE

def hello(): → Python is going to treat every line of code that it's indented underneath this one as the meaning of this function called 'hello'. The fact that the () are empty means that this function at the moment is not going to take any inputs, no arguments. The colon means stay tuned for some identation: everything that's indented benetah this line of code is going to be a part of this function.

def hello(to): → In this case, the function has been designed to take a parameter a single parameter as input and I'm using the value of that parameter which I called 'to' to plug into 'print' so that I see not only hello but also the person's name.
    print("Hello,", to)
name = input("What's your name? ") → Here not only I'm calling the function 'hello' I'm passing as input the name variable as an argument so that's what's gets passed into 'hello'.
hello(name)
what's Happening Here is essentially this even though the variable is called name here when the function itself is called the computer assumes that that
1:37:361 hour, 37 minutes, 36 secondssame value is now called two so name is essentially copied to another variable called two so that in the context of
1:37:451 hour, 37 minutes, 45 secondshello I can say hello to that variable instead

you can give parameters default values we've seen that recall that with print there was a default value for sep
1:38:231 hour, 38 minutes, 23 secondsfor the separator there was a default value for end the line ending we can do that too and here's the syntax if you
1:38:301 hour, 38 minutes, 30 secondswant the value of this parameter by default if not provided by the programmer to be equal to quote unquote
1:38:381 hour, 38 minutes, 38 secondsworld you literally do that in the same line you're defining the function
I'm still just defining a
1:38:461 hour, 38 minutes, 46 secondsfunction called hello it takes a parameter called two but I'm assigning it with the equal sign a default value
1:38:541 hour, 38 minutes, 54 secondsof quote unquote world just in case the programmer doesn't call hello with an argument

It's also worth noticing that if the function is declared after the calling of it, the interpreter will output a NameError when the code is executed it. If a function it's used, it must already exist by the time you are calling it. But that would create a problem meaning writing the code backawrds, because you have to always define and the called it, wirting the code upwards.

For resolving that, the main part of the code has to go at the top of the file. The word 'main' is used for the function and this connotes to the reader that this is the main part of the program.

def main():
    name = input("What's your name? ")
    hello(name)

def hello(to="world"):
    print("Hello,", to)

Rearring the code this, allows for a better flow of the logic.
But this won't return or output anything: hello is being used insede of main but noone is telling python to actually use or call main.
For calling, at the end main() will do the job. It will execute main first and the hello.
I defined my function hello as taking an argument to and then I passed into that function the value of the variable that
1:43:461 hour, 43 minutes, 46 secondsI wanted to say hello to that is the variable called name

SCOPE
Refers to a variable only existing in the context in which you defined it.
In the example above, I'm deliberately passing main from my main function into
1:45:241 hour, 45 minutes, 24 secondsmy hello function and now in the hello function it technically has a different name it's called to in that context but that's fine it's completely up to each
1:45:311 hour, 45 minutes, 31 secondsindividual function to name its own variables or name its own arguments but this is a way now that I'm handing to the hello function the value of that
1:45:391 hour, 45 minutes, 39 secondsvariable so it can be printed by hello as well

RETURNING VALUES FROM FUNCTIONS
A function does not only has a side effect per se but also has the ability to hand me back a value -recall that the input function returns a value, the string that the user typed in, recall that the int/float function returns a value that was passed into it.
The keyword 'return' returns a value explicitly.

TO RECAP: DIFFERENT TYPES OF DATA

STR > STRINGS

INT > INTEGERS > COULD BE ANY NUMBER OF INFINITE POSSIBLE VALUES

FLOAT > FLOATING POINT VALUES

BOOL > BOOLEAN VALUE > THEY CAN ONLY BE TRUE OR FALSE


-------------------- ADD EXAMPLE OF \n IN EXERCISES ----------------------

MD FORMAT
**ion:** Put `print("START")`
