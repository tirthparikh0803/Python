# Python Day 2 – Interview Questions and Answers

## 1. Why is Python dynamically typed?
Python determines a variable's type at runtime. You can reassign a variable to a value of another type.

```python
value = 10
print(type(value))
value = "hello"
print(type(value))
```

## 2. Is Python case-sensitive?
Yes. `name` and `Name` are two different identifiers.

## 3. Difference between int, float and string?
- `int`: whole numbers, e.g. `10`
- `float`: decimal numbers, e.g. `10.5`
- `str`: text, e.g. `"Python"`

## 4. Difference between `/` and `//`?
`/` performs true division; `//` performs floor division.

```python
print(10 / 3)
print(10 // 3)
```

## 5. Difference between `==` and `is`?
`==` compares values; `is` checks whether references point to the same object.

## 6. Explain AND, OR and NOT.
`and` requires both conditions to be true; `or` requires at least one; `not` reverses a Boolean result.

```python
print(5 > 2 and 8 > 3)  # True
print(5 < 2 or 8 > 3)   # True
print(not 5 > 2)        # False
```

## 7. What is the modulus operator?
`%` returns the remainder after division. It can help identify even and odd numbers.

## 8. Can we change a constant in Python?
Python does not enforce constants. Uppercase names such as `PI` are a convention indicating that a value should not be reassigned.

## 9. What happens when `"hello"` is converted to an integer?
`int("hello")` raises a `ValueError` because the text is not a valid integer representation.

## 10. Difference between a variable and a constant?
A variable is a name whose value may be reassigned. A constant is a value intended to remain unchanged; Python communicates this conventionally using uppercase names.
