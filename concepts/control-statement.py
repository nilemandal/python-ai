# control Statements
# if-else statement
number = 10
if number > 0:
    print("The number is positive.")
elif number == 0:
    print("The number is zero.")
else:
    print("The number is negative.")

# for loop
print("For loop:")
for i in range(5):
    print(i)

# while loop
print("While loop:")
count = 0
while count < 5:
    print(count)
    count += 1

# break statement
print("Break statement:")
for i in range(10):
    if i == 5:
        break
    print(i)

# continue statement
print("Continue statement:")
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)
