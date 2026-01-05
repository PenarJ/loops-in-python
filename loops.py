import sys as s
import random
from enum import Enum
# for loops are are used to iterate over a sequence for objects such as lists, tuples, sets, or strings
# executes blocks of code once for each item in the sequence 
# for is the keyword that starts the loop
# for specifies under the object in the list, tuple, set, or string (iterables)
# in is the connecting keyword
# iterable: collection of items that the loop will go through
# intended block is the loop body which is executed for every item
# examples: 

fruits = ["apple", "bannana", "cherry"]
for fruit in fruits:
    print(fruit)
    
# range function specifies the amount of iterations a for loop runs #
for i in range(3):
    print ("hello")
# Can specifiy the increment by which range counts by
for i in range(5, 101, 5):
    print(i)
else:
    print("Glad that's over")
# Iteration through indices and values using enumerate()
# accesses both the index and value of an item at once
# example:
for index, value in enumerate(['a','b','c']):
# index: zero-based numbered position of an elemnt within a sequence such as a list, string or tuple: .index()
        print(f"Index: {index}, Value: {value}")
# Nested loops: for or while loops can be placed inside eachother for nested data structures or levels of iterations
# useful when iterating over items in rows and columns on a grid.
# Example:
for i in range(2):
    for j in range(3):
        print(f"i = {i}, j = {j}")
for x in "Mississipi":
    print(x)

nums = [1, 2, 3, 4, 5]
for num in nums:
    for letter in 'abc':
        print(num, letter)
# Example 2:
names = ["Dave", "Sarah", "John"]
actions = ["codes", "eats", "sleeps"]

# for name in names: 
    # for action in actions: 
        # print(name + " " + action + ".")
for action in actions:
    for name in names:
        print(name + " " + action + ".")
# while  loops execute a block of code for as long as the conditions for it remain true
# Can be used for instances when the amount of iterations needed are unspecified: 
# such as asking a user for an input until read as valid
# body is also defined by identation
# When creating variable:

#counter = 1
#while counter < 6:

# While loop body

    #print(counter)
# Variable must be updated when in the loop
# If not updated, program will run indefinitely 

#counter = counter + 1

#Key concepts:
#while loop checks the condition before execution 
# therfore the program will not run if the statement is intially false
#Loop control statements:
# break statement can be used to stop a while loop regardless of conditions being true
# continue statement skips the code block of the current iteration to return to the beginning to check the condition
# else block can be used after while loop once iterations are naturally completed 
# While true: generates an infinite loop
#pass: null operation meant to serve as a placeholder for a statement to executed code that is currently unwanted
# Example:

while True:
    user_input = input("Enter 'yes' or 'no': ").lower()
    if user_input in ('yes', 'no'):
        print(f"You entered {user_input}")
        break #loop exits after valid input
    else:
        print("Invalid input, please try again.")
count = 1

while count < 10:
     print(count)
     count += 1
     value = 1
while value <= 10:
     value += 1 
     if value == 5:
        continue 
        print(value)
else: 
    print(f"Value is now equal to {value}")
    
name = input("Enter your name: ")

while name == "":
    print("You did not enter your name: ")
    name= input("Enter your name: ")
print(f"Hello {name}")
#using while not
food = input("Enter a food you like (q to quit): ")

while not food == "q":
    print(f"You like {food}")
    food = input("Enter another food you like (q to quit): ")

print("quitting...")

while True:
    answer = input("What is an iconic fruit that is red and round?").lower()
    if answer == "apple":
        print("That is correct!")
        break
    else: 
        print("Try again.")
gameon = True
while gameon:
    playgame = input("Would you like to play rock, paper, scissors? (Yes or No)").lower()
    if playgame == "yes":
        class RPS(Enum):
            ROCK = 1
            PAPER = 2
            SCISSORS = 3
        playgain = True
        while playgain: 
            playerchoice = input("\nEnter [1] for Rock,\n      [2] for Paper,\n   or [3] for Scissors")
            player = int(playerchoice)
            if player < 1 or player > 3:
                s.exit("You must enter 1, 2, or 3.")
            computerchoice = random.choice("123")
            computer = int(computerchoice)
            print(f"\nYou chose [{playerchoice}].")
            print(f"Python chose [{computerchoice}].\n")
            if player == 1 and computer == 3:
                print("You win!")
            elif player == 2 and computer == 1: 
                print("You win!")
            elif player == 3 and computer == 2:
                print("You win!")
            elif player == computer:
                print("Tie game!")
            else: 
                print("Python wins!")
            playgain = input("\nPlay again? \nY for Yes or \nQ to Quit\n\n")
            if playgain.lower() == "y":
                continue
            else:
                print("Thank you for playing!")
                break
        s.exit()
    elif playgame == "no":
        print("Request declined.")
        s.exit()
    else:
        print("invalid response")
    
    
    
