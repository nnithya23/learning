# age = int(input())

# if age >= 100:
#     print("not eligible") 

# elif age >= 18:
#     print("eligible")

# elif age < 0:
#     print("not born")

# else:
#     print("not eligible ")

# response = input("would you like food (Y/N)")

# if response == "Y":
#     print("have some food")
# else:
#     print("no food for you ")


# for_scale = True
# if for_scale:
#     print("item in scale")

# else :
#     print("not for scale ")

  
# PYTHON CALCULATOR


operator = input("enter the operator ( + / * -) ")

num1 = float(input("enter the num1 "))
num2 = float(input("enter the num2 "))

result = 0

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 - num2
elif operator == "/":
    result = num1 / num2

else:
    print(f"{operator} not valid")

print(round(result))




