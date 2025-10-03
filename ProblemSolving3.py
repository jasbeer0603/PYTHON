"""1. Write a programme to find a sum of all the even numbers up to 50.


sum=0
for i in range(1,51):
    if i%2==1:
        sum+=i
print(sum)
"""

#2.Write a programme to write first 20 numbers and their squared numbers.
"""
for i in range(1,21):
    print(i, i**2)
"""

#3.Write a programme to find sum of first 10 odd numbers Using while loop.
"""sum=0
x=0
while x<=20:
    if x%2 != 0:
        sum += x
    x+=1
print(sum)

"""

#4. Write a number to check if a  number is divisible by 8 and 12 up to 100 numbers.
"""
for i in range(1,101):
    if i%8==0 and i%12==0:
        print(i)

"""

#5.Write programm to create a billing system at a supermarket.
"""
while True:
    name=input("Enter your name: ")
    total=0
    while True:
        quantity=int(input("Enter the quantity of your item: "))
        value=int(input("Enter the value of item: "))
        total+=quantity*value
        #total = total+quantity*value
        repeat=input("Do you want to repeat?")
        if repeat=="No" or repeat=="no":
            break
    print("Name of the customer is ",name)
    print("Total of the customer is ",total)
    repeat2=input("Do you want to repeat?")
    if repeat2=="No" or repeat2=="no":
        break
"""