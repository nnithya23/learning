#temperatur conversion program 
unit = input("C/F")
temp = float(input(("enter the temperature : ")))

if unit == "C":
    temp = round((9 * temp) / 5 + 32 , 1)
    print (f"the temp is {temp} feharn heat")

elif unit == "F":
    temp = round((temp - 32) * 5 / 9 , 1)
    print (f"the temp is {temp} is celcious")

else:
    print(F"{unit} is invalid")