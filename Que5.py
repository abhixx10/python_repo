def special(s):
    letter = 0
    digits = 0
    special = 0
    for char in s:
        if char.isalpha():
            letter += 1
        elif char.isdigit():
            digits += 1
        else:
            special += 1
    return letter, digits, special
print(special("Deepak@123"))
                