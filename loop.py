# name = input("enter your name  ")

# while name == "":
#     print("you have not entered any name ")
#     name = input("enter your name  ")

#     print(f"welcome {name}")


# age = int(input("enter the age "))

# while age < 0:
#     print("age cant be negative ")
#     age = int(input("enter the age "))

num = int(input("enter the a no between 1 to 0"))

while num < 1 or num > 10:
    print(f"{num} is invalid")
    num  = int(input("enter the number "))

print(f"your number is  {num}")



