import requests

print("Hello, World!")
print("I'm learning Python for AI")
print("My name is [Nilesh Mandal]")
print("Today is a great day to code!")

response = requests.get("https://api.github.com")
print("GitHub API Status:", response.status_code)

string = "Hello, World!"
string1 = 'Hello World!'
string2 = """Hello World! with multiple lines support
See lines below
Line 1
Line 2
Line 3
Line 4
so on and so forth"""