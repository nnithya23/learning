import random 

options = ("rock","paper","scissor")
player = None
computer = random.choices(options)

player = input("enter a choice (rock , paper, sicessor) : ")


while player not in options:
    player = input("enter a choice (rock , paper, sicessor) : ")

print(f"player {player}")
print(f"computer {computer}")


if player == computer:
    print("its a tie : ")
    