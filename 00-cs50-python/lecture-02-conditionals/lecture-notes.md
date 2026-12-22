CS50 - Introduction to Programming with Python
LECTURE 02 - Conditionals - Notes

1 INTRODUCTION TO CONDITIONAL OPERATORS
Conditionals allow you to take the proverbial forks in the road withing your own code logically. They allow to ask questions and answer those quetstions in order to decide do you want to execute one line or code or another instead.

Python comes with a lot of built-in syntax operators:

> → greater than
> = → greater than or equal to
> < → less than
> <= → less than or equal to
> == → comparison
> != → not equal to

2 THE IF STATEMENT AND BOOLEAN EXPRESSIONS
(Complete with an 'if' definition)
In the following example:
if x < y:
    print("x is less than y")
The expresion: x < y is a boolean expression and it's a question that has a yes or no answer or technically a true or false answer.
The indentation tells Python that the print line should only be executed if the answer to the if line is in fact True.

The flowchart is a diagram of the exercise logic and more technically it shows the program's control flow: that is the ability of you and code to control the flow of a program generally from top to bottom.

3 CHAINING CONDITIONS WITH ELIF
It's kind of a succint one it's a conjunction between ELSE-IF which allows us to ask a question that takes into account whether or not a previous question had a true or false answer.

4 THE ELSE CATCHALL
In the case of the exercise with 3 elif, even though is logically correct it's not optimal design of the code. Logically if the two conditionals evalutate to false there is only one conditional that will evaluate to true. Once the first two scenarios are ruled out logically it's got to be the case that X must equal Y if it wasn't the case that it's less or grater than.

ELSE works as a catchall.
Using it allows to decrease the complexity of a program in the diagram perspective. The first one only using IF was long and stringy with lots of unnecessarily questions. The ELIF diagram was a little shorter and using ELSE allows the code to be more readable and simple.

5 LOGICAL OR OPERATOR
The OR operator evaluates to true if at least one of its operands is true, and only returns false when both operands are false.
In the pictorical representation thereof the first question that evaluates first if x < y. If it's true will print "x is not equal to y". If it false, it will evaluate the OR operator and we will evaluate x > y then. If it's true it will print the same again, but if it's false it will go to the 'else' portion of the conditional (that route being the false one) and will print 'x is equal to y'.

In programming, the dev shoul ask themselves if I could improve the code further, it could be subtle but could I improve the design. Could I ask fewer questions, could I tighten it up so to speak.

In the fourth image, The != operator is the not-equal-to (inequality) comparison operator: it checks whether two values are different and returns true (or True) if they aren't equal, and false (or False) if they are.

Just as the code is getting a little more compact with fewer and fewer characters so are these diagrams, these flowcharts capturing the relative simplification of each of those programs too.

NOTE ASIDE - Python enforces the indentation requrirement. One of the features arguably of Python is that it makes you indent your code or it will not work.

6 LOGICAL AND OPERATOR
The AND operator is a logical (or bitwise) operator that evaluates to true only when all of its conditions are true.
The and operator in Python is a logical operator used to combine two or more conditional expressions, returning True only if all operands evaluate to true.

NOTE ASIDE - It's very easy for the code to have lots of elif inside the if-else. So the question still remains: even though the code is correct can we tighten it up can we reduce the probability of bugs now or down the line, can we increase the readability of it and can we increase the efficiency of it. Can we get the computer to have to answer fewer questoins and still get the same result?

Exercise 9 - Ask the same number of questions but it's doing a little more succinctly still.

Exercise 10 - Instead of asking two questions every time, checking the lower bound and the upper bound of that range it's more optimal. It introduces a minor optimization that allows us to ask fewer questions but it's making the code arguably a little more readable, certainly more succint and then hopefully more maintanble longer term.

7 PARITY CHECK EXAMPLE (ODD/EVEN)
It's a program that refers whether a number is even or odd.
The operator used in this case it's called modulo operator (%): is used to calculate the reaminder when dividing one number by another number.

In Exercise 12, it's used a function as the boolean expression but that's ok because the function is prepared to return True if it's even or returns False if it's odd. And that's all I need in a conditional to make a decision to print Even or Odd.


8 PYTHONIC CODE DESIGN FOR CONDITIONALS
- Condense the if-else statement in return (Exercise 13)
- In Exercise 14, n % 2 == 0 either does or not have a remainder of zero. If it does, the answer is true. So just return the question. You don't have to wrap it explicity with an if-else.


9 THE MATCH STATEMENT
It uses the same idea of a conditional whereby you do something optionally based on the answer to some boolean expression. The keyword used for this is 'match'. It's similar to switch in other languages.
For: case _: this means that can evaluates whatever case that has not yet been handled.