text = input("Enter text: ")
lower = 0
upper = 0
numbers = 0
symbols = 0
space = 0
for ch in text:
    if ch.islower():
        lower = lower + 1
    elif ch.isupper():
        upper = upper + 1
    elif ch.isdigit():
        numbers = numbers + 1
    elif ch == " ":
        space = space + 1
    else:
        symbols = symbols + 1
print("Lowercase:", lower)
print("Uppercase:", upper)
print("Numbers:", numbers)
print("Symbols:", symbols)
print("Space:", space)
