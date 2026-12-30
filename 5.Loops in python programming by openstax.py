# 5.Loops 

# Loops are a block of code that is repeatedly executed while the condition is true.
# Loops come in handy if you want to repeatedly run a task, some are guaged and some run towards infinity.
# We shall relook both loops which is a for and a while loop as well as keywords like break and continue.

# 5.1 While loops
"""
name = "Douviq"
print(f"Hello {name}", end = "" ) # i almost forgot what the end = "" does, it joins two print statements as one,or maybe even more than print statements ,strings or other objects perhaps
print(" how are you") """

# Even numbers(Counting with a while loop)
# A program that checks even numbers from 1 to a desired number with the use of a while loop
# I never knew that the while loop can work like a for loop given a counter and for so long as the condition is true
"""
counter = 1  # an variable with an inital value of 1

while counter <= 20: # Loop condition to check if the counter variable is is less than or equal to 20
    if counter % 2 == 0: # an expression of an if statement within the while block to check for even numbers
        print(counter)
    counter += 1    # another loop expression that increases the counter variable by one

# Ive had the courtesy to make another counter for odd numbers
counter2 = 1
while counter2 <= 150:
    if counter2 % 2 != 0:
        print(f"{counter2},", end = "")
    counter2 += 1
"""
# Reading while loops
"""
word = str(input("Enter a word to see if it stops recuring:")).lower()
number = 1

while True:
    if word != "begin":
        number += 1
        print(f"This loop will never stop recuring.{number}")
    else:
        print("This loop has stop recuring")
        break    """

# Balancing  hippos
"""
Hippos = 0
answer = "Yes"

while answer == "Yes":
    Hippos += 1
    print(str(Hippos) + " Balancing hippos!")
    answer = input("Add another hippo?(Yes/No):").capitalize()"""

"""
# Sum of odd numbers:
# Here are three things that Ria has taught me that i find handy when using while loops

n1 = 1   # initializers ,they are variables that help with making the condition and will be further updated
n2 = 1
n3 = 0

while n3 <= 30: # loop conditon ,made from the initializers
    if n1 % 2 != 0 and n2 % 2 != 0:
        n3 = n2 + n1
        print(f"{n3},", end = "") 
    n1 += 1 # These are updators that help with updating the initailzers to meet the loop condition ,without these, the loop would be infinite
    n2 += 2
"""

# Exercises in while loops by Ria

#1.Counting
"""
# prints numbers from one to twenty
number = 1

while number <= 20:
    print(f"{number},", end = "")
    number += 1
"""
#2. Countdown
"""
# prints numbers that are to be counted down.
count = 10

while True:
    if count > 0:
        print(count)
    else:
        print("Liftoff!!!")
        break    
    count -= 1 # The updater must never be in the if block, It must always be in the while block to take effect
"""
#3 Even numbers:
# print even numbers from 1 to 20
"""
counter = 1
while counter < 20:
    if counter % 2 == 0:
        print(counter)    
    counter += 1    """

#4 Accumalator
"""
count = 1 # starting variable 
total = 0 # Initializer

while count <= 100: # Loop condition
    if count % 2 == 0:
        total = total + count #
    count += 1  # updater
 
print(total) # placing this outside the loop only gives the final sum ,as compared to inside you get the intermediate result in which i was thinking that way
"""    

#5.Interactive:
"""
# A simple guessing game
ques = str(input("Guess a number from 1 to 20:"))

while True:
    if ques == "7":
        print("You Guessed the right number") # wow a simple guessing game with just a while loop and if statements
        break
    else:    
        ques = str(input("Nope,Try again:"))"""

# 6. Number analyzer
"""
counter = int(input("Enter a number for the number analyzer:")) # user input, vital for the loop condition

count1 = counter
total1 = 0 # Necessary variables which are initiliizers 
count2 = 1
total2 = 0

while 1 < counter: # loop condition acting as the typical condition or base case.
    
    if count1 % 2 == 0:
        total1 = total1 + count1
    count1 -= 1


    if count2 % 2 != 0:
        total2 = total2 + count2
    count2 += 1
    counter -= 1

    if count2 % 2 == 0:
        even_sum += count1
        even_count += 1
    else:
        odd_sum += count2
        odd_count += 1

print(total1)
print(total2)
print(eve)
print(count2)"""


# 5.2 For Loop

# uses a container which is an object and iterates through the objects with the use of a range
"""
object = "A sword"

for c in object:
    count += 1
    print(c, "-", end = "")# having the print statment within the loop to avoid having iterated only through one object
print(count) # A sword 7? that is a pretty cool handle if you ask me."""

# The range function of a for loop
"""
for i in range(8): # A range function allows up to 3 arguments,if theres only one argument it means that its the end
    print(i, end = "")
"""
"""
for a in range(2, 9): # In this one the first argument is the starting number and the second argument is the number you are going to end on ,well atleast one less than the number
    print(a)     

for b in range(2,6,3):#   yes ive figured it out ,we know what the first two variables do but now the last or third variable is more like a step counter ,count the steps and print the next number(after the step number,its like a sequence)
    print(b) """
"""
for i in range(5, 0, -1): # If the third argument is a negative integer ,the sequence begins counting backwards.
    print(i)

for x in range (-1, -2, -1): # for the first two arguments ,you must consider the normal direction on how the go in the number line(considering that the first two arguments are negative integers)
    print(x)
# its also important to note that the second argument the end of the argument ,but it doesnt actually end on the number placed in that argument ,it end on the number before or after it ,depending on your counting sequence.
"""
"""
for a in range(1, 2, -1):
    print(a)                            
# output:an empty line,why though? is it because that the sequemce is zero, no if that where the case it would have still been displayed
"""
# Sequence
# A program that reads two values n1 and n2  with n1 < n2  and prints even and odd numbers in ascending and decending order
"""
n1 = int(input("enter a number:"))
n2 = int(input("eneter another number:"))

for i in range (n1, n2 + 1, 2): # one for loop for printing even numbers between the two integers(including both)
    print(f"{i}" ,end = '')

print("\n")

for  a in range(n2, n1, -1): # make sure to make the first argument bigger than the second if you want to count backwards
     if a % 2 != 0:
         print(f"{a}", end = "") """

# Counting spaces
"""
users = "Hi everyone"
n = 0

for char in range(1, len(users)):
    if users[char] == " ":
        n += 1
        print(f"You have {n} space(s) in your string") # wow this is a good way to find the index of a space in a string, i was thinking of using a for loop to iterate through the string but this is more efficient and less time consuming
        print(f"Space found at index {char}") # wow this is a good way to find the index of a space in a string, i was thinking of using a for loop to iterate through the string but this is more efficient and less time consuming
"""
        # 5.3 Nested loops 

# I remember this code from memeory when i learnt the basics of python way back, i loved the code and understood how it works=ed
# This is a good example of a nested loop
"""
for i in range (3): # outer loop controls how much to execute the inner loop 
    for j in range(2):# an inner loop controll how much to irrate through its irratebles and its ussually executed first(Well the innermost loop is executed first.then ascend up to the order of loops)
        print("Hip")
    print("Horray! \n")"""

# Nested while loop:Doctors appointment
"""
# a nest loop that shows the time of the doctors appointments since each appointment takes about 30 mins
hour = 8   # initializers(which can not always be zero by the looks of it)
minute = 0 

while hour <= 9:  # loop conditions(outer loop) (which can be referred from the initializers and in some cases other variables can be used in the loop condition)
    while minute <= 59: 
        print(f"{hour}:{minute:02d}") # inner loop (in which its the first to execute until it reachs the condions of the inner loop) (with a little extension that formats the trialing zero as time should be)
        minute += 30 

    hour += 1 # Another common way to represent an updater, updates the hour variable
    minute = 0 # This updater resets minutes to zero since its sixty in the inner loop   """

# number analyser
"""
i = 1

while i <= 4:
    j = 1
    while j <= 4:
        print(i * j ,end = " ")
        j += 1
    i += 1    
    print()
"""
"""
# number analyzer :(A nested for loop)
a = 1
if a <= 4:
     for i in range (4):
         b = 1
         if b <= 4:
              for j in range(4):
                  print(a * b , end = " ")
                  b += 1
         a += 1
         print()     
         """
"""
# a more simpler number analyser using a for loop
for i in range(4):
    for j in range(4):
        print(i * j , end = " ")
    print()    """

# This is an example of a mixed nested loop ,and even i an puzzled by what it does
# wow this iterates through the numbers in the list while printing out even numbers less than the numbers in the list.
"""
numbers  = [12, 5, 3]

i = 0
for n in numbers:      
    while i < n:
        print(i, end = "")
        i += 2
    i = 0 
    print()    """

# The number triangle:
"""
i = 1
k = 9
while i <= 9:
    j = 1
    while j <= k:
        print(j, end = " ")
        j += 1
    k -= 1
    i += 1
    print()
print(" ")
print("Finish!")    
"""

# two triangles
"""
i = 1
k = 5
j = 1
m = 5

while i <= 4:   
    for a in range(1, k):
        print("*", end = "")
    k -= 1
    i += 1
    print()

while j <= 4:   
    for a in range(1, m):
        print("+", end = "")
    m -= 1
    j += 1
    print()
"""

# Break and continue statements
# Break statements
"""
name = "Douviq"
for char in name:
    if char == "v": 
        continue # Skip the rest of the loop body for this iteration
    print(char)

for name in range(1,len(name)):
    if name[0] == "D":
        print("The name starts with D") # Testing out something with the index of the string, i was thinking of using a for loop to iterate through the string but this is more efficient and less time consuming
        break # Exit the loop after finding the first occurrence

if name[0] == "D":
    print("The name starts with D") # Testing out something with the index of the string, i was thinking of using a for loop to iterate through the string but this is more efficient and less time consuming
"""


# Continue statements 
"""
i = 10
while i >= 0:
    i -= 1
    if i % 2 != 0:
        continue # Skip the rest of the loop body for this iteration
    print(i) # prints even numbers from 10 to 0
"""
# 5.5 Loop else 
"""
numbers = [1, 3, 4, 6 , 7, 59, 37]
numbers.remove(59)
numbers.append(59)
for i in numbers:
    if i == 59:
        print("Found 59")
        break
else:              # This is another term known as loop else which only runs once the loop is completely done terminating, even if it has a break statement
    print("59 has not been found")       """

"""
# Sum of values less than 10:
# a python program that adds all integers less than 10,if integer is greater than 10, no output is displayed

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] # A list to work with
numbers.remove(10)
numbers.append(10) # some list operations or functions or whatever
numbers.remove(10)
n = 0 # Variable to help with the counting

for i in numbers: # the for loop defines a variable(i lowkey forgot about that small fact)
    if i < 10: # A conditon in the for loop which only allows numbers less than 10 to proceed
        n += i # simples calculation for the summing
    else: # Another branch(but no a loop else) that breaks the loop if number is 10 or greater
        break
else:  # Loop else that prints the output of the sum of numbers(note that this will not run is the break statement is triggered in the loop(no output))
    print(f"The sum of all intergers less than 10 is {n}")

# i can always update this to my liking, if i want it to add bigger numbers or smaller numbers, The examples gave me an idea because i understood them ,thank God for them though i shall continue understanding them
"""

# Prime numbers:
n =  int(input(":"))
number = 5


for i in range(1, n):
    if number % i != 0:
        print("This is a prime number")
    else:
        print("This is not a prime number")