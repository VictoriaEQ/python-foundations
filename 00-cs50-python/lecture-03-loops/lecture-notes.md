CS50 - Introduction to Programming with Python
LECTURE 03 - Loops - Notes

LOOPS
Gives the ability to do something again and again, a cycle of sorts.

1 THE WHILE LOOP
It's one way to express what's called a loop. A block of code that's going to do something as many times as it's required.
While rather leaves us the particulars of how we express ourselves to do something again and again.
While is a construct that allows me to ask a question again and again.


2 INFINITE LOOPS AND CONTROL
If I'm initializing i to three—that is, setting it equal to three on line one—then I'm asking the question: while i does not equal zero—and that's going to be true, because it does not equal zero, it obviously equals three—print "meow".
The way a while loop works is that the Python interpreter just keeps going back and forth. It goes from line one to line two, then to line three, and then it goes back to line two to ask the question again. If the answer is still true, it goes to line three. It then goes back to line two; if the answer is still true, it goes back to line three. And to your point, if you're never actually changing the value of i—it's always three—you're just going to be looping literally forever, and this is an accidental infinite loop.

For Exercise 4, it's start at 0 but going up to but not through 3. It's a good practice to do it this way.

Both Exercise 3 and Exercise 4 are counting up.
In both loops, the variable i starts at a lower number and increases by 1 on each pass until it hits the stopping condition:
• Exercise 3: Starts at 1 and counts up to 3 (1 → 2 → 3), stopping when i becomes 4.
• Exercise 4: Starts at 0 and counts up to 2 (0 → 1 → 2), stopping when i becomes 3.


3 LISTS DATA STRUCTURE
It's a way of containing multiple values all in the same variable. It's noted using [].


4 THE FOR LOOP AND ITERATING OVER LISTS
It allows to iterate over a list of items.
FOR simplifies the use of WHILE and it just says if you want a variable like 'i' (a number) and you know in advance how many times you want this loop to execute (three times, for example), we will just specify what it is you want 'i' to take on as values explicitly.

Exercise 5 - This loop will be automatically initialized by Python to be zero, then "meow" will be printed. Then Python will automatically update i to equal 1, and "meow" will be printed. Then Python will automatically update i to be 2, and "meow" will be printed. Because that's it for the values in that list, Python will stop, and it will only "meow" a total of three times.
What is the list? The list in this program is exactly [0, 1, 2]. Notice the square brackets—those aren't parentheses; those are square brackets that represent a list. That's how you know visually as the programmer, and that's how Python knows as the language, that you intend for that to be a list.

SEARCH AND ADD TO THESE NOTES: CORNER CASES VS EDGE CASES


5 THE RANGE() FUNCTION
The way to improve Exercise 5 is to avoid manually specify the list of values. For that, it's used a built-in function that already gives the list that we need. The function used is range() that returns a range of values. It expects an input at least one argument. And that number is going to be the number of values you want back. Those values are going to start at zero. The numbers will go up to but not through the number you specify.

We could analyze it more clearly with the next example.
Instead of doing this:
    print("/")
    print("/")
    print("/")

    Output:
    /
    /
    /

We could use the range() and the underscore (because there's not an important variable to acknowledge in this case) to produce this version:
    for _ in range(3):
        print("/")
And the output will remain the same.


6 THE PYTHONIC UNDERSCORE DISCARD VARIABLE
In Exercise 7, a variable it's been defined but it's not used. And it's necessary logically because Python presumably has to use something for counting. It has to know what it's iterating over. But there's this convention in Python where if you need a variable just because the programming feature requires it to do, some kind of counting or automatic updating but the human doesnt' care about its value; a pythonic improvement would be to name that variable a single underscore (_). It signals to other devs, or yourself later that yes it's a variable but you don't care about its name because you're not using it later. It's just necessary in order to use this feature (the loop in this case).

In Exercise 8, there's another pythonic way of printing something three times. You can print what you want multiply it by the number of times that you want it and you will get back exactly that result.

In Exercise 9, the output is:
Meow
Meow
Meow
(space)
Three separate lines, followed by a trailing newline at the end. By default, there's a back slash. That could be resolved by adding end="", after the multiplication. And that would change the newline into nothing, meaning end="" will eliminate that additional blank line.


7 VALIDATING USER INPUT IN A WHILE LOOP
Using 'continue' and 'break' in a 'while True' Loop
In Exercise 10, it proposed that instead of repeating the action a number of seted times (three), the program will repeat the action a variable number of times. And the times of repetition will be given by the user. But the problem with this exercise is that you can't infinitely many times keep checking is it negative again and again (until the user gives a positive number).

Exercise 11 - A very common paradigm in Python when you want to get the user input that matched a certain expectation that you have: that it's all positive, that it's all negative or just somethign specific. To achieve that and also validate the user input a 'while' loop is used. There's also the use of keywords to control the loop: 'continue' and 'break'.
Using a 'while' loop deliberately induces a loop that by default it's going on for ever. And we are going to need a way to breaking out of this loop when we have the number we want. The convention specifyes that inside the loop, it has to have the question you care about (in this case, to ask the user for the number of times the action has to be executed). After that, the program would have to continue to prompt the user again for giving a better answer: the idea is that the code has to stay in the loop, recall the input function and hope that the user gives us a better answer. For that the keyword 'continue' is used, for continuing to stay whithin this loop. If that's not the case, the conditional goes into the 'else' portion of the code and just break out of the loop altogether using another keyword called 'break'. Break will break you out of the most recently begun loop.

Exercise 12 - A more compact version of E11, would be just tighned the code up using if n > 0 and then break. It also combines Input Validation (while) with Iteration (for).
while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("Meow")
The first four lines deliberately implement an infinite loop that otherwise by default is going to go forever. But I'm asking a question inside of that loop. After getting an int from the user (on line 2), I'm then checking: is it greater than zero?. If it is, the program will break even though the 'break' is indented twice, still has the effect of breaking out of the most recently begun while loop. Once the user gives you a positive value then we get to line six at which point we do the action that many times, because of lines 6 and 7.

The first part of the code is a very common paradigm in Python when you want to do something again and again but only until the user actually gives a value that you care about.

RANGE EXPECTS AN INTERGER. It doesn't take a list of strings, it takes a number and the result is a range of values.


8 MODULARIZING CODE WITH FUNCTIONS (AND RETURN IN LOOPS)
While the while loop is still inside get_number(), the real takeaway here is how to break a program into smaller, reusable functions and how return behaves inside a loop.

Exercise 13 - The meow function is going to have a side effect of printing 'Meow'. And the output is always going to be three times Meow because the 3 is hardcoded.

Exercise 14 - The return of a value gives the ability ultimately to return explicitly a value so that the function has not just a side effect necessarily but it actually hands back an actual value to the user.
If the keyword 'break' is used to get out of the loop but you need to hand back a value from a function, you still have to use the return keyword now explicitly either in the loop or outside of the loop but still inside of the function.


9 LISTS
They allow to work with more data, larger data sets.
If you have a variable, and you want to go inside of that variable and get a specific value, that's to say to indext into the list, square brakets + numbers are used inside the print (Exercise 15). Lists in Python are 0 indexed. The first item on a list is in the location zero and so forth.

In Exercise 16 --> Iterating over lists using numbers in Python. And there's no need to know in advance how long the actual list is.


10 THE LEN FUNCTION
This function will tell you the length of a list.
Exercise 17 > It nestes the functions. If I first get the length of the students list (that's going to be three) then I pass that return value as the argument to 'range', that's going to give me back a range of values (0,1,2).

In Exercise 18, remember that print() can take two arguments separated with a space. The code in this exercise allows to have a ranking of the best students with the following output (in three diferent lines):
1 Hermione
2 Harry
3 Ron

Review of the FOR loop. In this case:
    for i in [0, 1, 2]:
        print("Meow")
It creates a variable called in this case 'i', then asignes 'i' to the first thing in the list. It then automatically assigns 'i' to the next thing in the list. And the same for the third thing in the list. And each time it does all of the indented code underneath. But it won't scale well if we want to do it more times. So 'range' is introduced:
    for i in range(3):
        print("Meow")
Adding 'range' has the effect of doing the same thing, it retuns a range of values a list of three things so the behavior is exactly the same.
If we examine Exercise 18, it's a combination of the different concepts: I'm still creating a FOR loop, I'm still creating a variable called 'i', I want to do it over a range of values. But how many values? If we use the lenght function and pass to the length funciton the list of values (length purpose is to tell me how long this list is: in this case 3), so that's almost as though before I had something like this (that hard code 3):
    students = ["A", "B", "C"]
    for i in range(3):
        print(i + 1, students[i])
But the idea is not have to hard code a number: we want to dynamically figure out how many students are in the class. So we compose or nest all this ideas resulting in the next version of the exercise:
    students = ["A", "B", "C"]
    for i in range(len(students)):
        print(i + 1, students[i])


11 DICTIONARIES AND KEY-VALUE PAIRS
TO REMEMBER: TYPES OF DATA --> INT, STR, FLOAT POINTS VALUES, BOOLS, LISTS. Now we add DICTIONARIES (dicts).
Python dictionaries are a data structure that allows you to associate one value with another. They use the curly brackets {}
The format of a dictionary is {KEY : VALUE}

A dictionary is a collection of values that allows to associate keys with values.

In a dictionary there's two concepts that relate to one another: key and value (something associated with something else). A list is just a set of multiple values but a dictionary is sort of two-dimensional.
For the exercise, let's think we need to associate a student with the class they attend. It could be resolve with lists at first glance (but eventually the most best practice will be using dictionaries in Exercise 19):
    students = ["Student A", "Student B", "Student C"]
    classes = ["Class 1", "Class 2", "Class 3"]
It this case, whoever is first in the students variable lives in the first value in classes. But is not practical when there are many studentes and classes to track.

In Exercise 19, when print is used and the students is called; it's needed to index into it, to go inside 'students'. What's interesting is whereas lists have locations that are numeric (Student 1 will be 0, Studen 2 will be 1, Student 3 will be 2), dictionaries allow to use actual words as your indices (indexes) to get inside of them.

Let's scalate things slightly here and transition from looking at the pattern in Exercise 19 (hardcoding values) to printing the values out more dinamically. In Exercise 20, when you use a FOR loop in Python to iterate over a dictionary, by design it iterates over all of the keys. So the only values that will be printed will be the students.

But we need both the keys and the values printed. Exericse 21 --> For that, we use the name of the key to index into the dictionary.
We've used this configuration, when 'i' was a number:
    for i in range(len(students)):
        print(i + 1, students[i])
We can also with a dictionary use a string. So if the student's name is the key, then 'students[student]' will go to the first student and get back their class and so forth with the other students.
    for student in students:
        print(student, students[student])

When we use a FOR loop with a DICTIONARY, it allows me to set 'student' equal initially to 'Student 1', then the next iteration of the loop, the next cycle sets 'student' equal to 'Student 2' and so forth. That's what the Python interpreter does for you when it sees a FOR loop.
It's very similar to run a FOR loop over a LIST, but rather than iterate over the numeric location (0,1,2), it iterates over the keys.


12 LISTS OF DICTIONARIES
In Exercise 22, more information about each student is added and associated with each of them. In the exercise we will have a list of four students and each of those students is itself a dictionary (a collection of a key:value pairs).
There are four dictionaries with three pairs of key:value each. The keys are all the same for the four students, but they all have unique values.

The exercise also includes a new special keyword in Python called: None and it represents officially the absence of a value. We could put "" in the schedule key but it could be interpreted as if we forgot to add a value to it. Using None expresses that there wasn't an oversight regarding that value.

The second portion of the exercise, intergrates a FOR loop, that will allow to iterate over the list of students.
The first line will iterate over every student in the list (four times in this case, because there are four students). The second line will print out the value of the name key. The output is the four names only.
for student in students:
    print(student["name"])

In this exercise, we standarized the names of our keys to be 'name', 'class' and 'schedule'. And the values of those keyes can actually be the data (for example: Student 1, Class 1, Morning).

In Exercise 23, the information retrieved is not only the name of the student but also the class they take and their schedule. And that takes place in the second line of the FOR loop.

SIDE NOTE ABOUT DICTIONARIES - A feature of a dictionary is to get the data quickly and there are functions that you can use to sort the data, sift through it and do very performant operations.


13 NESTED LOOPS AND ABSTRACTIONS
In the spirit of integrating into our discussing the writing of functions of our own, the idea is to begin writing something a little more dynamic and solving more complicated problems ultimately. One of the nice things about functions is that they allow us to not just write code that we can use and reuse, they allow us to create abstractions. An abstraction is a simplification of a potentially more complicated idea.

A function that was created, gives the dev the possibility of changing the underlying implementation details fo them but so long as you don't change the name of the function, its paramenters or what it returns.

'main' doesn't need to know the underlying implementation of print_column() and when that implementation changes.

In Exercise 24 and Exercise 25, we are over engeeniering the solution to these problems by having print_column and print_row. And that's a useful problem solving technique as soon as your world or your problem does not look one-dimensional.
In Exercise 24 the print is vertical, in Exercise 25 is horizontal so the idea in Exercise 26 is to approach the printing of a 3x3 square.

We have to think that we will need to print the rows and the columns and we have to think not only cyclically (like a loop allows) but I need to think two-dimensionally as well. The logic behind this will be: left-right/top-bottom.

Inside print_square(size), we have the first outer loop:
    for i in range(size):
This line represents each of the rows and will ensure no matter what I do next that I can print out 1, 2 and 3 rows.