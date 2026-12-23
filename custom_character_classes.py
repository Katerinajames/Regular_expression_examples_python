
	import re

text = input("Enter a string:\t")

print(f"The string you have just entered is: {text}")

if re.fullmatch(r"[A-Z][a-z]*", text):
    print("The string is valid")
else:
    print("The string is not valid")  
 
     
	
