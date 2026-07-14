#weight converter


weight = float(input("enter the weight "))
unit = input("kilogram or pounds (K or P): ")

if unit == "K":
    weight = weight * 2.205
    unit = "kgs"
elif unit == "P":
    weight = weight * 2.205
    unit = "lbs"
else:
    print(f"{weight} is not valid")

print(f"your weight is {weight} {unit}")