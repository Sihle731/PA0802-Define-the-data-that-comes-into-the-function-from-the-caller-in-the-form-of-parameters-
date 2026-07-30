'''Question 1

Create a function called welcome that takes one parameter city and prints:

Welcome to <city>'''

def welcome(city):
    print(f"Welocome to {city}!")

welcome("Johannesburg")

'''Question 2

Create a function that takes two numbers and prints their difference.'''

def subtraction(num1, num2):
    z = num1 - num2
    print(f"The difference {num1} and {num2} is: {z}")

subtraction(100, 25)

'''Question 3

Create a function called introduce that takes two parameters:

name
age
Prints:

My name is <name> and I am <age> years old'''

def introduce(name, age):
    print(f"My name is {name} and I am {age} years old")

introduce("Lash", 31)

'''Question 4 

Explain the difference between a parameter and an argument.'''

#A parameter is the named variable in a function definition that describes what input the function expects.
#An argument is the actual value you pass to the function when you call it.