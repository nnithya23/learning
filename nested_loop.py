#nested_loop = loop inside another loop 

rows = int(input("enter the # rows: "))
columns = int(input("enter the # coloumns: "))
symbol = input("enter the symbol to use ")

for i in range(rows):
    for j in range(columns):
        print(symbol, end=" ")
    print()

    