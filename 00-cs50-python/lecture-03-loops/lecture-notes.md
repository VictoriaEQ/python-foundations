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

SEARCH FOR: CORNER CASES VS EDGE CASES


5 THE RANGE() FUNCTION
The way to improve Exercise 5 is to avoid manually specify the list of values. For that, it's used a built-in function that already gives the list that we need. The function used is range() that returns a range of values. It expects an input at least one argument. And that number is going to be the number of values you want back. Those values are going to start at zero. The numbers will go up to but not through the number you specify.


6 THE PYTHONIC UNDERSCORE DISCARD VARIABLE
In Exercise 7, a variable it's been defined but it's not used. And it's necessary logically because Python presumably has to use something for counting. It has to know what it's iterating over. But there's this convention in Python where if you need a variable just because the programming feature requires it to do, some kind of counting or automatic updating but the human doesnt' care about its value; a pythonic improvement would be to name that variable a single underscore (_). It signals to other devs, or yourself later that yes it's a variable but you don't care about its name because you're not using it later. It's just necessary in order to use this feature (the loop in this case).

In Exercise 8, there's another pythonic way of printing something three times. You can print what you want multiply it by the number of times that you want it and you will get back exactly that result.

In Exercise 9, the output is:
Meow
Meow
Meow
(space)
Three separate lines, followed by a trailing newline at the end. By default, there's a back slash. That could be resolved by adding end="", after the multiplication. And that would change the newline into nothing, meaning end="" will eliminate that additional blank line.


7 Dictionaries and key-value pairs
8 Lists of dictionaries
9 Nested loops and abstractions (Mario grid)