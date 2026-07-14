# #for loop 

# # for i in reversed(range(1, 11, 3)):
# #     print(i)


# # print("happy new year")

# iterating over a string 

# credit_card = "1234-5678-9012-3456"

# for i in credit_card:
#     print(i)


#break and continue 

# for i in range(1,21):
#     if i == 13:
#         break / continue #to sip over an iteration
#     else:
#         print(i)



#TIMER 

import time 

my_time = int(input("enter the time in seconds : "))

for i in range (1, my_time):
    second = i % 60
    minutes = int(i / 60) % 60 
    hours = int(i / 3600) % 24
    print(f"{hours:02}:{minutes:02} : {second:02} ")
    time.sleep(1)

    print("hii")
    
    