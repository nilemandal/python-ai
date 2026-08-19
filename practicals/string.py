s = "Hello, Nilesh mandal"
#print("Original String:", s);

su = s.upper()
# print("Uppercase String:", s)
sl = s.lower()
# print("Lowercase String:", s)
st = s.title()
# print("Title Case String:", s)
sc = s.capitalize()
# print("Capitalized String:", s)
scf = s.casefold()
# print(scf)

# print("Original String:", s)

sindex = "python"
# print('sindex:', sindex[1])
# print('sindex:', sindex[-2])
# print('sindex length:', len(sindex))
# print("Index of 't' in 'python':", sindex.index('t'));

slicing = "Hello, Nilesh mandal"
# print("Slicing from index 0 to 5:", slicing[0:5])
# print("Slicing from index 0 to 5:", slicing[:10])
# print("Slicing from index 0 to 5:", slicing[10:])
# print("Slicing from index 0 to 5:", slicing[::-1])
# s = "Python"
# s[0:3]   → 'Pyt'      # start inclusive, stop EXCLUSIVE
# s[:3]    → 'Pyt'      # omit start = from beginning
# s[3:]    → 'hon'      # omit stop  = to end
# s[:]     → 'Python'   # full copy
# s[::-1]  → 'nohtyP'   # step -1 = REVERSE
# s[::2]   → 'Pto'      # every 2nd character
# s[1:5:2] → 'yh'
# s[-3:]   → 'hon'      # last 3 characters

# print("Double Quote String:")
# print('Single Quote String:')
# print("""Triple Quote String:
# Multi-line String
# """)
# print("Escape Sequences:")
# print("New Line:\nThis is a new line.")
# print("Tab:\tThis is a tab.")

# f-strings
# name = "Nilesh"
# age = 25
# print(f"My name is {name} and I am {age} years old.")

# split = "Hello, Nilesh mandal"
# print("Split String:", split.split(","))

#string formatting
# name = " Nilesh "
# age = 25
# print("My name is {} and I am {} years old.".format(name, age))
# print("My name is {0} and I am {1} years old, and reside in {2}".format(name, age, 'Navi Mumbai'))
# print("My name is {name} and I am {age} years old.".format(name=name, age=age))
# print(name.strip())  # Remove leading and trailing whitespace
# print(name.lstrip())  # Remove leading whitespace
# print(name.rstrip())  # Remove trailing whitespace

# search
# print("abc" in "xabc")
# print("hello".find("Z"))
# print("AB".startswith(("A","C")))

# Replace
# print("ABC".replace("A","B"))
# print("CCBA".replace("A","B", 1))

# Checks
# num = "12"
# print(num.isdigit())
# print("12.5".isdigit())
# print("-5".isdigit())
# print("".isdigit())
# print("abc".isalpha())
# print("abc1".isalpha())
# print("abc1".isalnum())
# print("   ".isspace())

