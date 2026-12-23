

# String Validator (custom_character_classes.py)

A simple Python script that validates whether a user-entered string matches a specific pattern.

## Description

The program asks the user to enter a string and checks if it follows these rules:

- Starts with **exactly one uppercase letter** (A-Z)
- Followed by **zero or more lowercase letters** (a-z)
- No spaces, numbers, symbols, or other characters are allowed

### Valid examples
- `A`
- `Hello`
- `Python`
- `Z`

### Invalid examples
- `hello` (starts with a lowercase letter)
- `HELLO` (contains uppercase letters after the first one)
- `Hello World` (contains a space)
- `A1` (contains a number)
- `Python3` (contains a number)

## Requirements

- Python 3.x
- No external libraries required (only uses the built-in `re` module)

# Simple Regex Example with `re.findall` ( function_find_all.py)

## Description
This is a basic Python example that demonstrates how to use the `re` module to find all occurrences of a specific substring in a string.
