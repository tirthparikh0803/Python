# Day 1 – Python Programming Fundamentals 🐍

## 📌 Overview
Today, I started my Python programming learning journey as part of my internship.

I focused on understanding Python fundamentals, basic syntax, data types, operators, and user input/output.

## 📚 Topics Learned

### 1. Introduction to Python
- Python is a high-level, interpreted programming language.
- It is used in web development, automation, AI, machine learning, and data science.
- Python has simple and readable syntax.

### 2. Variables
Variables are used to store data.

```python
name = "Tirth"
age = 21
city = "Ahmedabad"

print(name)
print(age)
print(city)
```

### 3. Python Data Types

| Data Type | Example |
|---|---|
| Integer | 10 |
| Float | 10.5 |
| String | "Hello" |
| Boolean | True / False |

Example:

```python
a = 10
b = 10.5
c = "Python"
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))
```

### 4. Difference Between = and ==

- `=` is an assignment operator.
- `==` is a comparison operator.

```python
a = 10
b = 10

print(a == b)
```

Output: `True`

### 5. Difference Between == and is

- `==` checks whether two values are equal.
- `is` checks whether two references point to the same object.

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)  # True
print(a is b)  # False
```

### 6. Logical Operators

Python has three main logical operators:

- AND
- OR
- NOT

```python
a = 10
b = 20

print(a < 15 and b > 15)
print(a > 15 or b > 15)
print(not(a > 15))
```

### 7. Membership Operators

- `in` checks whether an element exists.
- `not in` checks whether an element does not exist.

```python
fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
print("orange" not in fruits)
```

### 8. Type Conversion

Type conversion means converting one data type into another.

```python
a = "100"

b = int(a)

print(b)
print(type(b))
```

### 9. Input and Output

- `input()` takes information from the user.
- `print()` displays information.

```python
name = input("Enter your name: ")

print("Welcome", name)
```

### 10. Difference Between / and //

- `/` performs normal division.
- `//` performs floor division.

```python
a = 10
b = 3

print(a / b)
print(a // b)
```

Output:
```text
3.3333333333333335
3
```

## 💻 Practical Programs

### Program 1: Addition of Two Numbers

```python
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = num1 + num2

print("Addition:", result)
```

### Program 2: Even or Odd Number

```python
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
```

## 🎯 Key Learnings

- Understood Python fundamentals.
- Learned variables and data types.
- Practiced operators and expressions.
- Understood type conversion.
- Learned user input and output.
- Practiced basic Python programs.

## 🚀 Day 1 Outcome

Successfully completed the introduction to Python programming and practiced basic Python concepts with practical examples.

**Learning Status:** Day 1 Completed ✅

#Python #PythonProgramming #LearningJourney #Internship #Coding #100DaysOfCode
