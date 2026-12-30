# 7. Modules 
""" Before we begin, a few things i took note of, what is the difference between a module and a library?:
- A module is a single file that contains code(math, random, datetime)
- A library is a collection of modules(often said to be 100+, A good example is numpy and pandas)"""

# We've inadvently used some modules up to this point and it is said that modules are predefined functions


import greetings

""" Okay first of ,this is freaking mind blowing,i can create my own modules(by using functions since a
module is a predefined function) and save it in its own .py file and then use the import keyword to import
it into the program i want to use it in. And the modules you create can also use other modules for more 
functionality."""

"""
name = str(input("What is your name?:")).capitalize()
greetings.greet(name)
greetings.bye(name)
greetings.morning(name)
"""      


# 7.2 Importing names

# The from keyword, keyword
# This allows you to only acess only afew selected parts of the module and rather than the whole lot

from math import pi

print(f"pi is equall to {pi:.2f}") # you can use it without even calling the foldername
print(pow(2, 3)) # This works because its a built in function of math....

# Name collisions

"""Different programmers may write the some modules over and over, this makes a name collision,in which
a function is defined more the once, the function that was recently defined is the valid function which
overwrites all of the functions before it"""

# Heres an example of a Name collision
from conversion import km2mi # weve imported a function

def km2mi(km):            # weve redefined the function we just imported 
    result = km * 2       # in which it just doubles kilomerters
    return result

print(km2mi(3)) # This print statement will use the most recently defined function

# Importing a specific part of a function reduces memory footprint
# importing the entire modules avoids name errors because module.name is used
# Some languages allows multiple functions for so long as they have different parameters, this is known as function overloading

# 7.3 Top level code

# side effects
# Side effects happen if unintended code outside the function defination run in the module
# Make sure to not have any lingering code outside the function otherwise they will cause unexpected behaviours


# using the __name__
# using the condition if __name__ == __"main"__ usually doesnt cause side effects
# and its said to be True if the module is run and false when it is imported
"""
import math

print(math.__name__) #(output ;math) This is a rough example and just a copy of the code that is in the conversion module
print(__name__) # output :__main__

import conversion
print(conversion.a) # We actually have imported the same module that we are using (Output math)
print(conversion.b) # output: conversion"""

# Using the help() function
# This is a convieneint way to find out more about a module or several modules you had your eyes on

#import conversion 
#help(conversion)
"""
import random
#help(random)

import datetime
#help(datetime)
print(datetime.time(12, 23, 43)) # this function displays timeformat(quite handy if you ask me, ill use it somewhere in a project)

import math
help(math)"""

# You can also get help on a specific part of the module rather than the whole chunck of it
# Help on functions
import random
#help(random.randint) 
#help(random.choice) 

# Testing the choice part of the random module
fruits = ['grapes', "apples", "mangoes", 'bananas']
a = 0
while a < 10:
    print(random.choice(fruits))
    a += 1

import statistics # This is the newest module im knowing ,and as i developer you gotta know some modules out of the vast sea of them
#help(statistics.median)
#help(statistics.mode)

import calendar # again another new module that i thing will be useful in future projects
print(calendar.SUNDAY)
# help(calendar.SUNDAY) # Still alot to know and alot to explore am i right?

""" The above examples are python modules in pythons standard library (batteries include)
 Sometimes pythons standard library isnt enough for some tasks, so we introduce the python package index(PyPI)
 which is pronounced as "pea why pea eye" has some modules for demanding task ,here as some modules i found intresting"""
# oh and by the way the PyPI libraries are known as Third party libraries (One of pythons most valued traits)
# pandas
# Numpy
# Tensorflow
# Django
# movie.py
# arrow

# some practice with the datetime module
import datetime as dt
today = dt.datetime.now() # print the current date and time
print(today)

help(dt)












