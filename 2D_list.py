#2D List == it is list made up off list 
fruits = [ "apple" , "orange" ,"banana", "coconut"]
vegetables = ["celery", "carrots", "potatos"]
meats = ["chicken","fish", "turkey"]

# to create a 2d list we need to create a one dimension list 
groceries = [fruits, vegetables, meats]


print(groceries[0][1])
#iterate in a 2d list we can use a nested loop

for collection in groceries:
    for food in collection:

        print(food, end=" ")
        
    print()
