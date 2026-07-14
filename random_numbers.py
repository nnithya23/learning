# import random
# high = 100
# low = 1
# options = ("rock", "paper", "scissor")
# #to choose from an option
# option = random.choice(options)
# #if we want to shuffel 
# random.shuffle(options)
# #random.randint(1,6) # it selects random numbers from 1 o 6

# NUMBER GUESSING GAME 

import random

lowest_num = 1
highest_num = 100

answer = random.randint(lowest_num, highest_num)
guessess = 0
is_running = True

("Python number guessig game ")
print(f"select a number between {lowest_num} and {highest_num}")

while is_running:


    guess = input("enter your number: ")


    if guess.isdigit():
        guess = int(guess)
        guessess += 1


        if guess < lowest_num > highest_num:
            print("invalid number")
            print("plesse select a valid number")

        elif guess < answer:
            print("too low , try again")
        elif guess > answer:
            print("too high try again")
        else:
            print(f"correct and {answer}")
            print(f"no of guess: {guessess}")


    else:
        print("invalid")
        print(f"select a number between {lowest_num} and {highest_num}")
 