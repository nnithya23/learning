


while True:
    principle = float(input("enter the principle amount"))
    if principle < 0:
        print("principle is invalid")
    else:
        break

while True:
    rate = float(input("enter the rate of intrest"))
    if rate < 0:
        print("rate is invalid")
    else:
        break

while True:
    time = float(input("enter the time of intrest"))
    if time < 0:
        print("time is invalid")
    else:
        break

total = principle * pow((1 + rate / 100), time)

print(f"balane amount for {time} and the total amoun is ....{total}")







     