# Number examples
integer_num = 42
float_num = 3.14
print("Integer Number:", integer_num)
print("Float Number:", float_num)

# String examples
string = "Hello, World!"
string1 = 'Hello World!'
string2 = """Hello World! with multiple lines support
See lines below
Line 1
Line 2
Line 3
Line 4
so on and so forth"""
print("String 1:", string)
print("String 2:", string1)
print("String 3:", string2)

# String concatenation
string3 = string + " " + string1
print("Concatenated String:", string3)

# Repetition
repeated_string = string * 3
print("Repeated String:", repeated_string)

# String formatting
name = "Nilesh"
age = 25
formatted_string = f"My name is {name} and I am {age} years old."
print("Formatted String:", formatted_string)

# String methods
upper_string = string.upper()
lower_string = string.lower()
print("Uppercase String:", upper_string)
print("Lowercase String:", lower_string)

# String slicing
sliced_string = string[0:5]
print("Sliced String:", sliced_string)

# String length
string_length = len(string)
print("Length of String:", string_length)

# String membership
is_hello_in_string = "Hello" in string
print("Is 'Hello' in string?", is_hello_in_string)

# String replacement
replaced_string = string.replace("World", "Python")
print("Replaced String:", replaced_string)

# String splitting
split_string = string.split(", ")
print("Split String:", split_string)

# String joining
joined_string = " ".join(split_string)
print("Joined String:", joined_string)  

# String stripping
stripped_string = "   Hello, World!   ".strip()
print("Stripped String:", stripped_string)  

# String finding
find_index = string.find("World")
print("Index of 'World' in string:", find_index)

# String counting
count_world = string.count("World")
print("Count of 'World' in string:", count_world)

# String startswith and endswith
starts_with_hello = string.startswith("Hello")
ends_with_world = string.endswith("World!")
print("Does string start with 'Hello'?", starts_with_hello)
print("Does string end with 'World!'?", ends_with_world)

# String isalpha and isdigit
is_alpha = string.isalpha()
is_digit = string.isdigit()
print("Is string alphabetic?", is_alpha)
print("Is string numeric?", is_digit)   

# String isspace
is_space = "   ".isspace()
print("Is string whitespace?", is_space)

# String islower and isupper
is_lower = string.islower()
is_upper = string.isupper()
print("Is string lowercase?", is_lower)
print("Is string uppercase?", is_upper)

# String istitle
is_title = string.istitle()
print("Is string title case?", is_title)

# String zfill
zfilled_string = string.zfill(20)
print("Zfilled String:", zfilled_string)

# String ljust and rjust
ljust_string = string.ljust(20, '-')
rjust_string = string.rjust(20, '-')
print("Left Justified String:", ljust_string)
print("Right Justified String:", rjust_string)

# String center
centered_string = string.center(20, '*')
print("Centered String:", centered_string)

# String partition
partitioned_string = string.partition(", ")
print("Partitioned String:", partitioned_string)

# String rpartition
rpartitioned_string = string.rpartition(", ")
print("RPartitioned String:", rpartitioned_string)  

# String splitlines
splitlines_string = string2.splitlines()
print("Splitlines String:", splitlines_string)  

# String expandtabs
expanded_string = "Hello\tWorld".expandtabs(4)
print("Expanded Tabs String:", expanded_string)

# String translate
translation_table = str.maketrans("Helo", "Jxyz")
translated_string = string.translate(translation_table)
print("Translated String:", translated_string)

# String casefold
casefolded_string = string.casefold()
print("Casefolded String:", casefolded_string)  

# String encode and decode
encoded_string = string.encode("utf-8")
decoded_string = encoded_string.decode("utf-8")
print("Encoded String:", encoded_string)
print("Decoded String:", decoded_string)

# String format_map
data = {"name": "Nilesh", "age": 25}
formatted_map_string = "My name is {name} and I am {age} years old.".format_map(data)
print("Formatted Map String:", formatted_map_string)

# String isidentifier
is_identifier = string.isidentifier()
print("Is string a valid identifier?", is_identifier)   

# String isprintable
is_printable = string.isprintable()
print("Is string printable?", is_printable)

# String isdecimal
is_decimal = string.isdecimal()
print("Is string decimal?", is_decimal) 

# String isnumeric
is_numeric = string.isnumeric()
print("Is string numeric?", is_numeric) 

# String isascii
is_ascii = string.isascii()
print("Is string ASCII?", is_ascii) 

# String isalnum
is_alnum = string.isalnum()
print("Is string alphanumeric?", is_alnum)  

# String removeprefix and removesuffix
removeprefix_string = string.removeprefix("Hello, ")
removesuffix_string = string.removesuffix(" World!")
print("String after removing prefix:", removeprefix_string)
print("String after removing suffix:", removesuffix_string) 

# String case conversion
capitalized_string = string.capitalize()
print("Capitalized String:", capitalized_string)    

# String formatting with format()
formatted_string2 = "My name is {} and I am {} years old.".format(name, age)
print("Formatted String with format():", formatted_string2)

# String formatting with % operator
formatted_string3 = "My name is %s and I am %d years old." %(name, age)
print("Formatted String with % operator:", formatted_string3)   

# String formatting with Template
from string import Template
template = Template("My name is $name and I am $age years old.")
formatted_string4 = template.substitute(name=name, age=age)
print("Formatted String with Template:", formatted_string4)

# String formatting with f-string
formatted_string5 = f"My name is {name} and I am {age} years old."
print("Formatted String with f-string:", formatted_string5)

# String formatting with str.format()
formatted_string6 = "My name is {name} and I am {age} years old.".format(name=name, age=age)
print("Formatted String with str.format():", formatted_string6)

# String formatting with str.format_map()
formatted_string7 = "My name is {name} and I am {age} years old.".format_map(data)
print("Formatted String with str.format_map():", formatted_string7)

# String formatting with str.format() and positional arguments
formatted_string8 = "My name is {} and I am {} years old.".format(name, age)
print("Formatted String with str.format() and positional arguments:", formatted_string8)

# String formatting with str.format() and keyword arguments
formatted_string9 = "My name is {name} and I am {age} years old.".format(name=name, age=age)
print("Formatted String with str.format() and keyword arguments:", formatted_string9)

# String formatting with str.format() and mixed arguments
formatted_string10 = "My name is {0} and I am {age} years old.".format(name, age=age)
print("Formatted String with str.format() and mixed arguments:", formatted_string10)

# String formatting with str.format() and nested fields
formatted_string11 = "My name is {name} and I am {age} years old.".format(name=name, age=age)
print("Formatted String with str.format() and nested fields:", formatted_string11)

# String formatting with str.format() and alignment
formatted_string12 = "My name is {name:<10} and I am {age:>5} years old.".format(name=name, age=age)
print("Formatted String with str.format() and alignment:", formatted_string12)

# String formatting with str.format() and padding
formatted_string13 = "My name is {name:*^10} and I am {age:0>5} years old.".format(name=name, age=age)
print("Formatted String with str.format() and padding:", formatted_string13)

# String formatting with str.format() and number formatting
formatted_string14 = "My name is {name} and I am {age:.2f} years old.".format(name=name, age=age)
print("Formatted String with str.format() and number formatting:", formatted_string14)

# String formatting with str.format() and date formatting
from datetime import datetime
current_date = datetime.now()
formatted_string15 = "My name is {name} and I am {age} years old. Today is {date:%Y-%m-%d}.".format(name=name, age=age, date=current_date)
print("Formatted String with str.format() and date formatting:", formatted_string15)

# String formatting with str.format() and time formatting
formatted_string16 = "My name is {name} and I am {age} years old. The current time is {time:%H:%M:%S}.".format(name=name, age=age, time=current_date)
print("Formatted String with str.format() and time formatting:", formatted_string16)

# Numbers Data Types
# Integer
integer_num = 42
print("Integer Number:", integer_num)   

# Float
float_num = 3.14
print("Float Number:", float_num)   

# Complex
complex_num = 2 + 3j
print("Complex Number:", complex_num)

# Boolean
boolean_value = True
print("Boolean Value:", boolean_value)

# String
string_value = "Hello, World!"
print("String Value:", string_value)    

# List
list_value = [1, 2, 3, 4, 5]
print("List Value:", list_value)

# Tuple
tuple_value = (1, 2, 3, 4, 5)
print("Tuple Value:", tuple_value)  

# Set
set_value = {1, 2, 3, 4, 5}
print("Set Value:", set_value)

# Dictionary
dict_value = {"name": "Nilesh", "age": 25}
print("Dictionary Value:", dict_value)

# None
none_value = None
print("None Value:", none_value)    

# Type Conversion
# Integer to Float
int_to_float = float(integer_num)
print("Integer to Float:", int_to_float)    

# Float to Integer
float_to_int = int(float_num)
print("Float to Integer:", float_to_int)

# Integer to String
int_to_string = str(integer_num)
print("Integer to String:", int_to_string)

# String to Integer
string_to_int = int("42")
print("String to Integer:", string_to_int)

# Float to String
float_to_string = str(float_num)
print("Float to String:", float_to_string)

# String to Float
string_to_float = float("3.14")
print("String to Float:", string_to_float)

# Complex to String
complex_to_string = str(complex_num)
print("Complex to String:", complex_to_string)

# String to Complex
string_to_complex = complex("2+3j")
print("String to Complex:", string_to_complex)
