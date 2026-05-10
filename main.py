# Task 1

name = "John"
age = 25
height = 5.9
is_student = True
fruits = ["apple", "banana", "orange", "mango", "grape"]

# Print variables and their data types
print("Name:", name, "| Type:", type(name))
print("Age:", age, "| Type:", type(age))
print("Height:", height, "| Type:", type(height))
print("Is Student:", is_student, "| Type:", type(is_student))
print("Fruits:", fruits, "| Type:", type(fruits))



# Task 2:


user_age = int(input("\nEnter your age: "))


if user_age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")



# Task 3: Loops
# =========================

# For loop Print numbers from 1 to 10
print("\nNumbers from 1 to 10:")
for number in range(1, 11):
    print(number)

# While loop: Print even numbers between 1 and 20
print("\nEven numbers between 1 and 20:")
num = 2

while num <= 20:
    print(num)
    num += 2


# Task 4
# Create a list of 5 fruits
fruit_list = ["apple", "banana", "orange", "mango", "grape"]

# Print fruits in uppercase, skip banana
print("\nFruits in uppercase (banana skipped):")

for fruit in fruit_list:
    if fruit == "banana":
        continue
    print(fruit.upper())