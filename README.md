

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


# Simple Regular Expression Search Example (metacharacters_restrict_matches.py)

A small Python script that demonstrates how to use the `re` module to check if a string starts with a specific character.

## Description

This script searches for the letter **"I"** at the beginning of the string `"I like maths"` using a regular expression.

- Pattern used: `^I`
  - `^` → means "start of the string"
  - `I` → the character to match

## Requirements

- Python 3.6 or higher (recommended)

# Regex Word Match Example   (metacharacters_restrict_matches2.py)

A simple Python script that demonstrates how to use regular expressions (`re` module) to check if a specific word appears at the end of a string.

## Description

The script searches for the word `"task"` at the end of the given string using the regular expression pattern `task$`.

- If a match is found, it prints the matched word.
- 
- If no match is found, it prints a message indicating there is no match.

## Requirements

- Python 3.6 or higher (recommended)


# String Replacement with Regular Expressions  ( replace_srings2.py)

A simple Python example that demonstrates how to replace characters in a string using the `re` module.

## Description

This script replaces every occurrence of the letter **"s"** with the letter **"x"** in the string `"I like regular expressions"` using `re.sub()`.

## Requirements

- Python 3.x (no external packages required)

# Searching for a Word with Regular Expressions ( search_function.py)

A simple Python example that demonstrates how to search for a specific word in a string using the `re` module.

## Description

This script searches for the word **"is"** inside the string `"Python is a fascinating programming language"` using `re.search()`.  
If the word is found, it prints the matched text. Otherwise, it displays a message saying the word was not found.

## Requirements

- Python 3.x (no external packages required)

# Splitting a String with Regular Expressions ( split_function.py)

A simple Python example that demonstrates how to split a string using the `re` module.

## Description

This script attempts to split the string `"Hello	there"` (which contains a tab character) using `re.split()`.

## Requirements

- Python 3.x (no external packages required)

# Validating a 5-Digit Number with Regular Expressions (validating_a_zipcode.py)

A simple Python example that checks whether a string consists of exactly 5 digits using the `re` module.

## Description

This script uses `re.fullmatch()` to verify if the string `"23458"` contains **exactly 5 digits**.  
If it matches, it prints `"It is valid"`. Otherwise, it prints `"It is not valid"`.

## Requirements

- Python 3.x (no external packages required)


