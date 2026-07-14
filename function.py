# #Function -- reusable code 
# #function_name(argument)

# def happy_birthday(name, age):
#     print(f"happy birthday to {name}")
#     print(f"you are {age} old")

# def display_invoice(username, amount, due_date):
#     print(f"hello {username}")
#     print(f"your bill of ${amount:.2f} is due on {due_date}")

# display_invoice("nithya" , 100 , "01/02")


#return = it is used to end a function and send a result back to the caller

# def add(x, y):
#     z = x + y
#     return z
# def sub(x, y):
#     z = x - y
#     return z

# def mul(x, y):
#     z = x * y
#     return z

# def div(x, y):
#     z = x / y
#     return z

# print(add(1, 2))


# def create_name(first, last):
#     first = first.capitalize()
#     last = last.capitalize()
#     return first + " " + last

# full_name = create_name("spongebob", "pants")

# print(full_name)


 #--------------default argument----------------------
# def net_price(list_price, discount=0, tax=0.05):
#     return list_price * (1 - discount) * (1 + tax)

# print(net_price(500))

# print(net_price(500, 0,01))
# print(net_price(500, 0.01, 0))


#COUNT UP TIMER

# import time 

# def count(start=0, end):
#     for x in range(start, end+1):
#         print(x)
#         time.sleep(1)
#     print("done")

# count(0, 10)


#------------------keyword argument----------------------
 # passed as an identifiers 
#improves redability , order doesnt matter

# def hello(greeting, title, first, last):
#     print(f"{greeting} {title}{first} {last}")

# hello("hello", title="Mr." , last="kim", first="min")          
#
# 
# -------------------Arbitrary arguments --------------------
# 
# *args = allows you to pass multiple non - key arguments pack in tuple 
# *kwargs = pass multiple non key arguments uses dictinary  
#


# def add(*args):
#     total = 0
#     for arg in args:
#         total += arg
#     return total

# print(add(1,2,3)) 

# *kwargs

# def print_address(**kwargs):
#     for key, value in kwargs.items():
#         print(key,value)

# print_address(street= "kallekkad",
#               city="palakkad",
#               state="kerala",
#               zip="1234")



def shipping_lable(*kwargs, **kwargs):
    pass
