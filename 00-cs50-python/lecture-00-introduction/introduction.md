CS50's INTRODUCTION TO PROGRAMMING WITH PYTHON

DAVID J. MALAN

# Introduction to Python

## 1. What is Python?

Python is a **high-level, general-purpose, interpreted, dynamically typed, and multi-paradigm programming language**.

It was designed to prioritize code readability, simplicity, and developer productivity while providing a powerful set of tools for building software.

Python is widely used in several areas of computing, including:

- Software development
- Web development
- Data science and data analysis
- Artificial Intelligence and Machine Learning
- Scientific computing
- Cybersecurity and network automation
- System administration and scripting

Python is an open-source language, meaning that its source code and development are publicly available under an open-source license.

## 2. A Brief History of Python

Python was created by **Guido van Rossum**, a Dutch programmer, in the late 1980s at the Centrum Wiskunde & Informatica (CWI) in the Netherlands.

Its development began as a successor to the ABC programming language. Guido wanted to create a language that was easy to read, powerful, and suitable for practical software development.

A brief timeline:

- **1989:** Guido van Rossum began developing Python.
- **1991:** Python was first publicly released.
- **2000:** Python 2.0 was released, introducing several important language features.
- **2008:** Python 3.0 was released, introducing significant changes to the language.
- **Today:** Python continues to evolve through the work of its international developer community, coordinated by the Python Software Foundation (PSF).

The name *Python* was inspired by the British comedy television show *Monty Python's Flying Circus*, rather than the snake.

## 3. Main Characteristics of Python

### 3.1. High-Level Programming Language

Python is a high-level programming language.

A high-level language provides abstractions that allow developers to work with concepts closer to human reasoning and problem-solving rather than directly manipulating computer hardware.

For example:

```python
numbers = [10, 20, 30]
total = sum(numbers)

print(total)
```

Python allows developers to work with lists, variables, and built-in functions without manually managing memory addresses or processor registers.

**High-level languages generally:**

- Are easier for humans to read and write.
- Hide many hardware-specific implementation details.
- Provide abstractions such as data structures and functions.
- Improve developer productivity.

### 3.2. Interpreted Programming Language

Python is commonly described as an interpreted programming language.

An interpreted language is generally executed through an interpreter, a program that processes instructions and carries out their operations at runtime.

However, there is an important technical detail: Python, particularly its most widely used implementation, CPython, does not simply execute the original source code directly.

The typical execution process is:

1. The programmer writes Python source code (`.py`).
2. CPython compiles the source code into an intermediate representation called **bytecode**.
3. The Python Virtual Machine (PVM) executes that bytecode.
4. The program produces its output.

Simplified execution flow:

```text
Python Source Code (.py)
          |
          v
       Compiler
          |
          v
    Python Bytecode
          |
          v
 Python Virtual Machine
          |
          v
    Program Execution
```

This process is why Python is commonly classified as an interpreted language, even though compilation is also involved.

*Note: This description refers to the standard CPython implementation. Other Python implementations may use different execution strategies.*

### 3.3. Dynamically Typed Language

Python is dynamically typed.

This means that variable types are determined at runtime, and programmers do not generally need to explicitly declare a variable's type before assigning a value.

Example:

```python
value = 100
value = "Hello, Python"
```

The same variable can reference an integer and later a string.

Python determines the type of the object associated with the variable during execution.

### 3.4. General-Purpose Language

Python is a general-purpose programming language.

It is not restricted to a single type of application or problem domain. It can be used to develop many different kinds of software, from small automation scripts to large-scale applications.

### 3.5. Multi-Paradigm Language

Python supports multiple programming paradigms, including:

- **Procedural Programming:** Organizing instructions into procedures and functions.
- **Object-Oriented Programming (OOP):** Organizing code around objects and classes.
- **Functional Programming:** Using concepts such as functions as first-class objects, higher-order functions, and immutable data.

This flexibility allows developers to choose an appropriate programming approach depending on the problem.

### 3.6. Cross-Platform Language

Python is cross-platform.

Python programs can run on different operating systems, including Windows, Linux, and macOS, provided that the appropriate Python implementation and dependencies are available.

### 3.7. Automatic Memory Management

Python provides automatic memory management.

Developers generally do not need to manually allocate and deallocate memory for every object.

In CPython, memory management primarily relies on reference counting, supplemented by a cyclic garbage collector that detects certain reference cycles.

---

# 4. High-Level vs. Low-Level Programming Languages

Programming languages can be classified according to their level of abstraction from the computer's hardware.

The distinction concerns **how much hardware-related detail the programmer must handle directly**.

## 4.1. High-Level Languages

High-level languages provide abstractions that make programming easier for humans.

They allow developers to focus on application logic rather than the specific operations performed by the processor.

Examples:

- Python
- Java
- JavaScript
- C#
- Ruby

Example in Python:

```python
print("Hello, World!")
```

A single instruction produces output without requiring the programmer to manage the underlying hardware operations.

## 4.2. Low-Level Languages

Low-level languages provide less abstraction from the hardware.

They allow programmers to work closer to the processor, memory, and other hardware resources.

Two important categories are:

**Machine Language**

The lowest-level programming language, consisting of binary instructions (bits) that a particular processor architecture can execute directly.

Example (illustrative binary representation):

```text
10110000 01100001
```

**Assembly Language**

A low-level language that represents processor instructions using symbolic mnemonics rather than raw binary values.

Example (x86 assembly):

```asm
MOV AX, 5
ADD AX, 3
```

Assembly instructions are translated into machine code by an assembler.

## 4.3. High-Level vs. Low-Level Comparison

| Characteristic      | High-Level       | Low-Level                |
| ------------------- | ---------------- | ------------------------ |
| Abstraction         | Higher           | Lower                    |
| Human readability   | Generally easier | Generally more difficult |
| Hardware dependency | Generally lower  | Generally higher         |
| Memory management   | Often automated  | Often more explicit      |
| Hardware control    | More indirect    | More direct              |
| Examples            | Python, Java, C# | Assembly, Machine Code   |

**Important:** High-level does not mean better, and low-level does not mean worse. They serve different purposes.

For example, Python is useful for automation and rapid development, while assembly is useful when direct control over processor instructions is required.

---

# 5. Compiled vs. Interpreted Languages

Another way to classify programming languages is by how their programs are translated and executed.

This distinction concerns **how source code is processed before and during execution**.

## 5.1. Compiled Languages

A compiler is a program that translates source code into another representation, often machine code, before the resulting program is executed.

In a traditional native compilation workflow:

1. The programmer writes source code.
2. The compiler translates the source code into machine code.
3. The resulting executable can be loaded and executed by the operating system.

Simplified execution flow:

```text
Source Code
     |
     v
  Compiler
     |
     v
 Machine Code
     |
     v
 Executable Program
     |
     v
 Execution
```

Examples of commonly compiled languages include:

- C
- C++
- Rust
- Go

**Advantages:**

- Native machine code can execute without requiring the original source code at runtime.
- Compilation can perform extensive optimization.
- Programs can achieve high execution performance.

**Considerations:**

- Compilation takes place before execution.
- Native executables are generally specific to an operating system and processor architecture.

## 5.2. Interpreted Languages

An interpreter is a program that executes instructions at runtime by processing an intermediate representation or other executable form.

In a typical interpreted workflow, the interpreter is responsible for carrying out the program's operations.

Simplified execution flow:

```text
Source Code
     |
     v
  Interpreter
     |
     v
 Runtime Execution
```

Examples commonly described as interpreted languages include:

- Python
- Ruby
- JavaScript
- PHP

**Advantages:**

- Often provides a convenient development and testing workflow.
- Can support interactive execution.
- Generally does not require the programmer to produce a standalone native executable before running a program.

**Considerations:**

- An interpreter or compatible runtime is generally required.
- Runtime interpretation can introduce additional execution overhead compared with optimized native machine code.

## 5.3. Compiled vs. Interpreted Comparison

| Characteristic       | Compiled                                  | Interpreted                                  |
| -------------------- | ----------------------------------------- | -------------------------------------------- |
| Translation          | Before execution in traditional workflows | During runtime or through runtime processing |
| Execution            | Often through native machine code         | Through an interpreter or runtime            |
| Runtime dependency   | May not require the compiler              | Generally requires a runtime                 |
| Performance          | Often faster after optimization           | May have additional runtime overhead         |
| Development workflow | Usually includes a compilation step       | Often supports direct execution              |

---

# 6. An Important Distinction: These Are Two Different Classifications

One of the most important things to understand is that **high-level vs. low-level and compiled vs. interpreted describe different characteristics of programming languages and their execution models.**

They are not mutually exclusive classifications.

A programming language can be high-level and compiled, high-level and interpreted, or even support multiple execution strategies.

For example:

| Language   | Abstraction level                         | Common execution model                        |
| ---------- | ----------------------------------------- | --------------------------------------------- |
| Python     | High-level                                | Bytecode + virtual machine                    |
| C          | Relatively low-level compared with Python | Native compilation                            |
| Java       | High-level                                | Bytecode + JVM, often with JIT compilation    |
| JavaScript | High-level                                | Runtime execution, often with JIT compilation |
| Assembly   | Low-level                                 | Assembled into machine code                   |

### Why is Python considered interpreted if it also compiles code?

Because compilation and interpretation are not mutually exclusive processes.

In the standard CPython implementation, source code is first compiled into bytecode, which is then executed by the Python Virtual Machine.

Therefore, describing Python as interpreted is a useful general classification, but saying that Python is *never compiled* would be technically incorrect.

Also, compiled and interpreted are not intrinsic properties that every implementation of a language must share. Different implementations can execute the same language using different techniques.

---

# 7. Key Takeaways

- Python is a high-level, general-purpose, dynamically typed, multi-paradigm programming language.
- Python is commonly classified as interpreted.
- CPython compiles source code into bytecode before executing it through its virtual machine.
- High-level and low-level describe the degree of abstraction from computer hardware.
- Compiled and interpreted describe different approaches to processing and executing programs.
- A language can be high-level and still use compilation.
- The distinction between compiled and interpreted is not always absolute because modern language implementations frequently combine both approaches.

## References

- [Python Official Website](https://www.python.org/)
- [Python Documentation – Introduction](https://docs.python.org/3/tutorial/appetite.html)
- [Python Documentation – Execution Model](https://docs.python.org/3/reference/executionmodel.html)
- [Python Documentation – CPython Internals](https://docs.python.org/3/c-api/index.html)
- [Python Software Foundation](https://www.python.org/psf/)
