import requests

print("Hello, World!")
print("I'm learning Python for AI")
print("My name is [Nilesh Mandal]")
print("Today is a great day to code!")

response = requests.get("https://api.github.com")
print("GitHub API Status:", response.status_code)
print("GitHub API Response:", response.json())