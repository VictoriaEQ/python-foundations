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


3 The for loop and iterating over lists
4 Lists data structure
5 The range() function
6 The pythonic underscore discard variable
7 Dictionaries and key-value pairs
8 Lists of dictionaries
9 Nested loops and abstractions (Mario grid)