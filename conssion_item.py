#conssion stand program 
#dictionary example 
# dict is akey value pair
menu = {"pizza" : 3.00,
        "nachos" : 4.5,
        "popcorn" : 6.00,
        "fries" : 1.00,
        "chips" : 3.50,
        "pretzel" : 3.5,
        "soda" :3.0,
        "lemonade" : 4.25 }

cart = []
total = 0
print("--------------menue--------------")
for key,value in menu.items():
    print(f"{key:10}:${value:.2f}")

while True:
    food = input("select an item ( q to quit) : ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"total is : ${total : .2f}")


    


