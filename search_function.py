
import re

text = "Python is a fascinating programming language"

result = re.search(r"\bis\b", text)   # \b = word boundary (ολόκληρη λέξη)

if result:
    print(result.group())
else:
    print("The specific word was not found")
