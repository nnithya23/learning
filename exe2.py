#shoppy cart 

item  = input("what do you want to buy :")
price = float(input("what is the price"))
quanty = int(input("how may do you want"))

total = price * quanty

total = int(total)
print(total)
print(f"you have brouth {quanty} of {item} so the total is {total}")
