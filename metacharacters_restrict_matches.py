import re

text = "I like maths"

# Search for the letter "I" at the beginning of the string
match = re.search(r"^I", text)

if match:
    print(f"The word that matches our regular expression is {match.group()}")
else:
    print("There is no match")
