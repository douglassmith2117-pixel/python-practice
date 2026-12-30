# Boolean values

"""
 # This whole block of code is what i can remember from that other book from way back, i wish i can find it
online = False

if online is True: # "is" can also be used to compare objects just as "==" can do
    print("This person is online")
else:
    print("This person is not online")

favourite_food = "Pizzas"
number = 34

print(bool(number)) # How can i get a false value from you when all i state is nothing but true?
print(bool(online))             
print(type(online))                                                            

favourite_fruit = "grapes"
print(f"{favourite_food == favourite_fruit}") # The statement is false even though the two strings are of the same length, For it to produce a true statement ,the strings have to be perfectly identical
print(len(favourite_food), len(favourite_fruit)) # Just checking both of their lengths to see if im not mistaken
"""
# Type conversion using bool()
"""
name = "Douviq"
age = 19
phone_numbers = []
number = 0
ratio = 0.000001

print(bool(phone_numbers))# okay so an empty list gives me a false value,if thats the case then i guess an empty tuple and string can give me
# the same value, i wonder what it would be for an integer and a float to generate the same false value  

print(bool(name),bool(age)) # The bool() function can convert any data type to a boolean value, i never knew that for each data type came its o
# -wn type of explicit convertor function, but i wonder when it genarates something false since everything is valid

print(bool(number))# okay so for an integer, a zero renders a false value while the rest of the non zero integers(including negative numbers) are true,that said it is 
# applicable to floats as well

print(bool(ratio))# Though i thought that for so long as its zero ,regardless of it having non zero decimal points would make it invalid
# turns out that its still valid even though its just off by point one, for you to get a strict value from a float it must be strictly zero 
# including the decimal points"""

# Converting other Booleans to other data types(Yes ,i am curious on what the output of each statement would be)
"""
Boolean = True

# Okay so each one of these just gave me a very basic answer and the advanced data types gave me errors ,let look into each of them

print(int(Boolean))# This gave me an output of 1 ,a basic answer just one point away from zero
print(str(Boolean))# This gave me an output sting of itself,True not as a boolean but as a string(clever if you ask me)
print(float(Boolean))# This also gave me a very basic answer,just one point away from being false but in terms of float

# These more advanced data types gave me an error, stating that the objects arent iterable,though i dont know what iteration(doing something repeatedly
# has to do with this but thats that.)

# print(tuple(Boolean))
# print(list(Boolean))
# print(dict(Boolean))

v = 4
compare_result = (v < 4.0)
print(compare_result)

a = "dog"
compare_result = (a < "cat")
print(compare_result)"""

# Friday Boolean
'''
today = input("What's the date today?:")
in_love = ("Friday" == today.capitalize()) # This prograem was so easy and that wasnt fun, lets have a more fun one

print(in_love)
'''
# Its friday again, its saturday ,sunday .....WHAT!?
'''
Today = input("Whats todays date?:").capitalize()

if Today == "Monday":
    print(" WHAT!!!?, wasnt friday just yesterday, aw man, i hate mondays😭😭😭")
elif Today == "Tuesday":
    print("When will it be friday already,Tuesdays are for clowns😭😭😭")
elif Today == "Wednesday":
    print("I think i'll skip school today ,Wednesday is my day off🥱🥴")    
elif Today == "Thursday":
    print("I can feel it ,the light of the weekend ,friday is near,my savior😫😫😫")        
elif Today == "Friday":
    print("ITS FRIDAYYYY AGAINNNNNNNNN...!!!😂😎🤣🤪🍺🍻") 
elif Today == "Saturday":
    print("ITS SATURDAY🍻🍻🍻🍻 ")        
elif Today == "Sunday":
    print("SUNDAY😵😵😴🍺")
else:
    print("Um thats not a day,put todays day.") # i never knew that the else branch could be a sort of low tier way of handling an error with
# even the chamce do display the error message
'''
# Even numbers
"""
number = int(input("Enter a number to check if it is even or not:"))

if number % 2 == 0:
    print(f"{number} is even.")
elif number % 2 != 0:
    print(f"{number} is not even.")
else:
    print("invalid input")        
"""

# 4.2 If - else statements
"""
# Ticket price calculator  (my,you were a very tedious one to think about if i do say so myself)

age = int(input("Enter your age:")) # Necessary variables that contain input
day = input("Enter the day today:").lower()
student_card = input("Do you have a student card?(Yes or No):").capitalize()
days_in_week = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"] # a list of day to help handle invalid days

print("\n")

if age < 0 or age > 120:
    print("invalid age")
    exit()
elif age < 5 :
    Entry = "The entry is free" # One structure with multiple branches to help have conditions for the age 
    charge = 0
elif 5 <= age <= 12:
    charge = 4
elif 13 <= age <= 64:
    charge = 10 
elif age >= 64:
    charge = 6

if day not in days_in_week:
    print("invalid day")
    exit()  # A new function that i never knew of ,it stops the program on this if statement and it can prove usefull for stoping a program

elif charge == 0:
    
    if student_card == "Yes" and 13 <= age <= 64:
        charge = (charge) - 0.8  # if user has a student card and is between the age of 13 and 64 ,paid tickets are 20% off

    Entry = "The entry is free."

    print(    f"Age:{age} \n"
              f"Day:{day} \n"
              f"student card:{student_card} \n"
              f"Final price:${round(charge, 2) or Entry} \n"
              f"Enjoy the movie!")
    
elif day == "tuesday":
    charge = charge - 2 # all paid tickets are 2 % off on tuesdays

    if student_card == "Yes" and 13 <= age <= 64:
        charge = (charge) - 0.8 # if user has a student card and is between the age of 13 and 64 ,paid tickets are 20% off

    print(    f"Age:{age} \n "
              f"Day:{day} \n"
              f"student card:{student_card} \n"
              f"Final price:${round(charge, 2) or Entry} \n"
              f"Enjoy the movie!")
    
elif day in ["saturday", "sunday"]:
    charge += 3 # Since it costs three dollars more on a sunday.
    if student_card == "Yes" and 13 <= age <= 64: # nesting this condition in the other conditions so that it cant make any more errors,did this for the others as well
         charge = (charge) - 0.8   # if user has a student card and is between the age of 13 and 64 ,paid tickets are 20% off
    
    print(    f"Age:{age} \n"
              f"Day:{day} \n"
              f"student card:{student_card} \n"
              f"Final price:${round(charge, 2) or Entry} \n" 
              f"Enjoy the movie!")
else:
    if student_card == "Yes" and 13 <= age <= 64:
         charge = (charge) - 0.8  
    print(    f"Age:{age} \n"
                    f"Day:{day} \n"
                    f"student card:{student_card} \n"
                    f"Final price:${round(charge, 2) or Entry} \n" 
                    f"Enjoy the movie!")        
"""
# logical operators (the ones that i read are comparison and math operands)
 # "or", "and" operator
# i have an odd feeling that this can become more as time moves by.
"""
online = True
user = input('Enter name:').capitalize()

 # an error catcher or a base case is usually on the "if" statement
if user in ["Douglas", "Douviq"] and online: # using "in" rather than == because its cleaner and bugless and i can use a tuple or a list
    greeting = str(input(f"Welcome Master {user},how are you this evening? ")).lower()# used both the "and" and "not" logical operator, i never knew that i could use formatted strings in the input function, fascinating

    if greeting in ["fine", "okay", "good", "great", "nice"]:
        print(f"How splendid it is that you are {greeting} Master {user}")
    elif greeting in ["not good" , "not fine", "not okay", "unlikely"]:
        print(f"My apologies for you having such an unpleasant time, perhaps a hobby would lighten"
              f" the mood Master {user}?.")
    else:
        print("invalid input")    
elif not online:    
    print("Connection lost, check you internet connection")
else:
    print("invalid name") # else acts as though it a sort of last resort and all or a correction barrier
"""


# Lets say you want to sign  up for something and the program checks for one of either two things in the program(using the or comaprison operator)
"""
age = int(input("Enter your age:"))
student = input("Are you a student?(Yes/No):").lower()

if age < 0 or age > 120:
    message = "invalid age"
    exit()
elif age > 16 or student == "yes":
    message = "You are eligibel for the program"
elif student == 'no' or 0 < age < 17:
    message = "Not eligible"
else:
    message = "Invalid input"
"""
# not operator 
"""
offline = False
online = not offline  # The "not" operator adds more functionality to a condition and delivers true "if it is not the case",otherwise it brings false

print(online) 
"""

# speed limits 
"""
speed = int(input("Enter the current speed of the vehicle:")) # input from the user,which is just an interger

if speed < 0 :
    print("The speed never goes below zero.")   # A control flow block that that handles the appropriate otput message based on the speed from the input
    exit()
elif speed < 45:
    print("Thats a slow and steady pace for a motorist.")
elif 45 <= speed <= 70:
    print("Thats Good driving.")
else:
    print("Follow speed limits and safety rules." )    
"""

# 4.4 Operator precedence
 
# The underlying reason for this is that if a programm has multiple operators, which will execute first? 
# That is all up to the operator precedence, ive ranked the operands from highest to lowest.

# 1.Math operators \ Numerical operators
"""
i.Parenthesis - () (Please)
ii.Exponent - ** (Excuse)
iii.Multiplication  - * (My)
iv.Division - / (Dear)
v.Addition and subtraction - + (Aunt Sally)"""

# 2.Comparison operators
# <, >, =, == , !=, <=, >=

# 3.Logical operators
"""
not - The logical not operator
and - The logical and operator
or - The logical or operator
"""
# Conditional expressions have the lowest precedence of all.
# Associativity (because some operands can have the same order of precedence like division and multiplication.)
"""
print(7 / 3 * 9) # division is left associative ,
print(f"{2.33 * 9:.0f}") # This was just a confirmation of divisions left associativity

print(8 ** 7 ** 3)# Exponentation is right assosiative.which means that calculations begin from the rights
#  Associaitivity can be hard to remember, so just use parenthesis to reduces clutter and make the flow of calculations be yourself

"""

# 4.5 Chained decisions

# Elif statements and so forth
"""
score = int(input())

if score < 70:
     score += 10
# Wrong: # Using two if statements means that the conditions are vastly true at the intial for both staements, resulting in an
# incorrect output ,using the input 60
if 70 <= score < 85:
    score += 5
print(score)    


score = int(input())
if score < 70:
     score += 10
# correct:   The use of elif does just fine as the intermediate of if and else, and there can be many elif statements
elif 70 <= score < 85:
    score += 5
print(score)    """

# The dancing lights (Aurora)
"""
print("The dancing lights ,such i wonder i truely will see one day.")

wavelength = int(input("Enter any number(from 380-750) to know its corresponding spectrum of colour:"))

if 380 <= wavelength <= 449: # okay so by having a condition with two conditions to say ,that is known as a chained decision, i was wondering what it is
    spectrum = "Violet"
elif 450 <= wavelength <= 484:
    spectrum = "Blue"
elif 485 <= wavelength <= 499:
    spectrum = "Cyan"
elif 500 <= wavelength <= 564:
    spectrum = "Green"
elif 565 <= wavelength <= 589:
    spectrum = "Yellow"
elif 590 <= wavelength <= 624:
    spectrum = "orange" 
elif 625 <= wavelength <= 750:
    spectrum = "Red"    
else:
    print("invalid input")
    exit()

print(f"The wavelength of {wavelength} is of the {spectrum} Region.")                
"""

# 4.6 Nested decisions

# Meal orders
"""
# A program that acts as a menu for the users order at a restaruant
print("Welcome to captain cooks resturant!\n") # Welcome message to the user since its a restaraunt

meal_type = str(input("Are you taking lunch or diner?:")).lower()  # user input
valid_meals = [1, 2, 3, 4, 5] # a list to help with error handling

if meal_type not in ["lunch", "diner"]: # more low tier error handling but it does the trick on small scales
    print("invalid input")
    exit()

if meal_type == "lunch":
    print("The lunch classics include: \n"
          "1:Caesar salad \n"
          "2:Spicy chicken warp \n"
          "3:Butternut squash soup \n"
          "4:Chicken Sharwarma\n"
          "5:Hawaian pizza")
    
    meal_number = int(input("Enter the number of the dish you want to order:"))
    
    if meal_number not in valid_meals:
        print(f"invalid {meal_type} number.") # a nested structure with multiple branches
        exit()
    elif meal_number == 1:
        meal = "Caesar salad"
    elif meal_number == 2:
        meal = "Spicy chicken warp"
    elif meal_number == 3:
        meal = "Butternut squash soup"
    elif meal_number == 4:
        meal = "Chicken Sharwarma"
    elif meal_number == 5:
        meal = "Hawaian pizza"    


if meal_type == "diner":
    print("The diner classics include: \n"
            "1:Baked salmon \n"
            "2:Turkey burger \n"
            "3:Mushroom risotto\n"
            "4:Spicy beef Ramen \n"
            "5:Vanilla mini cake")

    meal_number = int(input("Enter the number of the dish you want to order:"))

    if meal_number not in valid_meals:
        print(f"invalid {meal_type} number.")
        exit()
    elif meal_number == 1:
        meal = "Baked salmon"
    elif meal_number == 2:
        meal = "Turkey burger" 
    elif meal_number == 3:
        meal = "Mushroom risotto"
    elif meal_number == 4:
        meal = "Spicy beef ramen"
    elif meal_number == 5:
        meal = "Vanilla mini cake"    

print(f"Your {meal_type} order:{meal}")          
"""
# 4.7 Condition Expressions
# These are the types of expressions that only are executed or expressed in only one line of code.
"""
name = str(input("what is your name?"))
if name in ["Douglas", "Douviq"]: # my favourite way of making a condition, if this in that(iterable),do this ,elif this not in that(iterable) ,do that
    print(f"Hello  Master {name}")  # A normal if else statements
else:
    print(f"hello guest")
"""
"""
name = str(input("What is you name?")).capitalize() 
print(f"Hello Master {name}") if name in ["Douglas", "Douviq"] else print("Hello Guest") # this is pretty clever if i do
# say so myself,conditional expressions are they,and in only one line,its more cleaner but one this to master is the placement
# of the condition and the expression.
"""

# conditional expressions can be assigned to variables
"""
y = 20 
z = 78
x = 50 if z > y else  10
print(x) 
"""
# Ping report 
"""
# conditional expressions are written in the form of the condition being in the middle like the example below
# Expression_if_true  if condition else Expression_if_not_true

ping = int(input("Enter your ping:"))
ping_report = "Low average" if ping < 150 else "too high"
print(f"Your ping is {ping_report}")""" # Yeah this one was easy.and that marks the end of decisions in python