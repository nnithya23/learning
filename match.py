# # match case ststements (switch ) : an alternative way of using if else 
# # it is more clear and more redable 

# def day_of_week(day):
#     match day:
#         case 1:
#             return "it is sunday"
#         case 2:
#             return "it is monday"
#         case 3:
#             return "it is tuesday"
#         case 4:
#             return "it is wednesday"
#         case 5:
#             return "it is thursday"
#         case 6:
#             return "it is friday"
#         case 7:
#             return "it is saturday"
#         case _:
#             return "not a valid day"
        
# print(day_of_week("pizza"))



pi = 3.14

def square(x):
    return x ** 2

def cube(x):
    return x ** 2

def circumference(radius):
    return 2 * pi * radius
        
def area(radius):
    return pi * radius ** 2


