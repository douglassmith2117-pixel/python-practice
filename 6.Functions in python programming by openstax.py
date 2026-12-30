# 6. FUNCTIONS IN PYTHON PROGRAMMING

# 6.1 Defining functions
# A Function is a block of code that does a specific task when it has been called , before this it must firsts be defined

# Cinema concession stands
# a little program that prints the things you are permited to carry in a cinema
# not much of a challenge ,no return statement, no parameters and no calculations, just i simple define as a print statement in the function
"""
def concessions():

    print(f"Food/Drinks options:$ 8 - 10 \n"
          f"Popcorn: $8-10 \n"
          f"Candy: $3-5 \n"
          f"Soft drink: $5-7 " )
concessions()
"""
# 6.2 Control flow and functions calling functions

# Terms and conditions prompt
# A Function that prompts the user to their terms and conditons and reads in either yes or no ,giving the appropriate response
# Yup the book did an update on making the main function call other function to completed a common goal
"""
def invalid_input():
    print("Invalid input stated")

def accepted():
    print("Thank you for accepting the terms.")

def rejected():
    print("You have rejected the terms and conditions.Thank you.")


def terms():
    term = str(input("Do you accept the terms and conditons?(yes or no):")).lower()
    if term not in ["yes", "no"]:
        invalid_input()
    elif term == "yes":
        accepted()
    else:
       rejected()

terms()
terms()
"""

# Liams laundry:
""" Though it may be my perspective of this but there something im not understanding to this program
 ive written the exercise independently but its purpose is what looses me ,you would want the user to
 input the washer and dryer count and then it just prints them out with additional info?Lemmie find out 
 what i can about disherwashers and make a better functional program than this"""
"""
def washers_open():
    washer_count = int(input(":"))
    return washer_count

def dryer_open():
    dryer_count = int(input(":"))
    return dryer_count

def laundromat_info():
    print("Liams laundry \n"
          "7am - 11pm \n"
          f"Open washers:{washers_open()} \n"
          f"Open dryers: {dryer_open()}")

laundromat_info()    
"""

# 6.3 Variable scope  (yeah i do remember the local and global stuff,yeah i totally thought that it had something to do with cod mobile)
# check Battle royale game launch side project

# 6.4 Arguements and Parameters
""" arguements are assigned to functions rather than relying on global variables, An argument is a value that is used
during a function call while a parameter is a pre defined variable that allow arguments in the function, this is usually 
during function defination"""


"""
def greeting(name): # Parameter defined during function defination
    print(f"Hello {name}, Its nice to meet you.")

name = str(input("What is Your name?:"))
greeting(name) # Argument assigned to the function during function call
"""
"""
# Area of a triangle

def print_area(base, hieght):
    result = (base*hieght / 2)
    print(f"Triangle area:{result}")
    return result

print_area(3, 4)

#Curving scores (This wasnt as hard as i thought it would be ,ive now learned how to irate the items in list as individual objects(with use of an index))

def print_scores(score, bonus):
    local_score = score.copy() # one copied list of the original is updated without affecting the real list on the outside
    for i in range(len(local_score)):
        local_score[i] += bonus
        print(f"{score[i]} would be updated to {local_score[i]}") # if you are not tampering with the orignal object,but just for displaying purposes, irating and outputing is fine and wont affect the programm

print_scores([67, 68, 72, 71, 69], 10)
"""

# 6.5 Return values

# A function is complete when it has returned a value(with the return keyword) to where the function was called in the program for it to be used through out the programm
# A function with no return value returns nothing(None - NoneType object)
"""
def add(a , b):
    result = a + b
    return result # Returning a value from a function is very vital especially if that value is going to be used elsewhere in the program

print( 8 + add(3, 39))
"""
# Another fascinating fact about functions is that if it has multiple branches(statements) it can also have multiple return values according to the statements      

# Estimated days alive
# A pyhton program that estimates the days the user has been alive based on their years.

"""
def day_calc(age):
    result = age * 365.24 # one funciton that calculates days and returns a value
    return round(result)

def days_alive(age):
    print(f"You have been alive for about {day_calc(age)} days") # Another function that call a function for nescessary ouptut display

days_alive(int(input("How old are you:")))
"""
"""
# Averaging lists
# A program that take the list and print out the average of list values

def no_of_list_items(list):
    for i in range(len(list)): # One function for counting how many things are in the list
        i += 1
    return i

def avg_list_items(list):
    k = 0
    for j in range(len(list)): # Another function that adds all items in the list and calculates the average in the list
         k += list[j] # This method of using a list as the range in a forloop and using those items using list items and j as an index accesor comes in preety handy
         
    average = round(k / no_of_list_items(list), 1)
    print(f"The average values of {list} is {average}")
    return average
    

names = ["Iann", "Douglas", "Douviq"]
names.append("Glaz")
names.clear()
names.extend([23, 42, 55, 32, 11]) 
numbers = names # thats one way to change a list name

avg_list_items(numbers)
"""

# 6.6 Keyword arguments ,default parameter values 

# Stream donations
# A program that allows someone to donate money to a stream or a streamer
# Uses a function with several arguments and default parameters depending on what the user wishes

def donate(amount=5, name="Anonymous", msg=""):
    print(f"{name} donated {amount} credits : {msg}")

donate() # no arguments, in which it just uses the default parameters
donate(388)# only one argument, the rest are default
donate(121, "Douviq")# Two arguments, one default
donate(122, "Glaz", "smooth driving")# Three positional arguments
donate(amount=322, name="Geralt", msg= "Good Game")# Three Keyword arguments
donate(200, "Douglas", msg="Best streamer of all time")# Two positional and one keyword arguments (in which positional arguments are assigned first)

# And that marks the end of functions