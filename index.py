"""
Program to print all possible two-character .com domain names.
The first character is always a letter ('a'-'z').
The second character can be a letter ('a'-'z') or a number ('0'-'9').
"""
print("Two-character domain names:")

letter1 = "a"
while letter1 <= "z":
    # First, go through all letters for the second character
    letter2 = "a"
    while letter2 <= "z":
        print(f"{letter1}{letter2}.com")
        letter2 = chr(ord(letter2) + 1)
    
    # Then go through all digits for the second character
    number2 = 0
    while number2 <= 9:
        print(f"{letter1}{number2}.com")
        number2 += 1

    letter1 = chr(ord(letter1) + 1)