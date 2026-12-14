Lecture 01 - Notes - Functions & Variables

Command **code hello.py** opens a new file.

Python is not only a language in which code is going to be written into, but it's also a program otherwise knows as an interpreter that has to be installed in the PC/server the cloud and then it can be runed that program, that interpreter passing to it as input the name of the file like the example (python hello.py) in the terminal.

That interpreter will handle the process of reading it top to bottom, left to right and translating it effectively into those zeros and ones that the computer can understand.

FUNCTION → It's an action or a verb that allows to do something in the program and programming languages comes with a predertermined set of functions. In the case of the example, print("hello world") the function is print.  when 39:1639 minutes, 16 secondsyou're talking about what you can pass to a function and what those inputs are called those are parameters when you 39:2439 minutes, 24 secondsactually use the function and pass in values in inside of those parentheses those inputs those values are arguments 39:3139 minutes, 31 secondsso we're talking about the exact same thing parameters and arguments are effectively the same thing but they terms you use from looking at the problem from different directions when we're looking at what the function can take versus what you're actually passing into the function

ARGUMENT → It's an input to a function that somehow influences its behaviour.

RETURN VALUES → If input can be though as an action/verb, it's important to have the return values using variables.

VARIABLES → It's created in the computer's memory and it stores a value. Variable is a container for a value (number, string, image, video) inside the program. Allows to store the input in a variable so its reuse it later.

OPERATORS

SINGLE EQUAL SIGN (=) is the assignment operator. It assign from right to left what the user's input is. The equal sign copies from the right to the left whatever the return value of the function on the right is.

PLUS SIGN (+) is used for additions of numbers and for concatenation of strings.

PSEUDECODE → Allows to putline the program even in advance. Structures the to-do list of the dev, especially if there's no idea how to write a code. Breaks a bigger program down into small bite-sze tasks.

COMMENTS → Use `#` to explain *why* a line of code works or leave notes for developers. Use `"""..."""` docstrings to document *what* a function, class, or module does, its inputs, and its outputs.

TYPES OF DATA
STR → Sequences of text


ANALYSIS - From the official documentation: [docs.python.org/3/builtins/functions.html#print](https://docs.python.org/3/builtins/functions.html#print) 

print(*objects, sep=' ', end='\n', file=None, flush=False)

Parameter 1 - *objects → the print function can take any number of objects

Parameter 2 - sep=' ' → separator 

Parameter 3 - end='\n' → Default value of end is \n. Means new line and it's a way textually of indicating to the PC effectively to move the cursor to the next line, creating a new line of text. 


POSITIONAL PARAMETERS → Values that are passed to print. The first thing that is passed to print gets printed first and so forth.

NAMED PARAMETERS → Like sep or end. They are optional because they can be passed at the print statement and they can also be used by name. 


STRING MANIPULATION - REFORMATTING

[docs.python.org/3/builtins/stdtypes.html#string-methods](https://docs.python.org/3/builtins/stdtypes.html#string-methods)
