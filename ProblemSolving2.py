"""1. Write a programme to check if a number is positive.
2. Write a programme to check whether a number is odd or even.
3. Write a programme to create area calculator.
4. Write a programme to check whether the past letter is a vowel or not.
5. Write a programme to cheque if a number is a single digit number two digit
number and so on up to 5 digit number.
"""

#1. Write a programme to check if a number is positive.

num = int(input("Enter a number: "))

if num>0:
    print("Number is positive.")


#2.Write a programme to check whether a number is odd or even.

num=int(input("Enter a number: "))

if num % 2==0:
    print("Number is even.")
else:
    print("Number is odd.")


#3. Write a programme to create area calculator.

print("***Area Calulator***")
print("Choose between 1-4")
print("1.Area of Square")
print("2.Area of rectanagle")
print("3.Area of circle")
print("4.Area of triangle")

choice=int(input("Select any one: "))

if choice==1:
    side=float(input("Enter the length of one side"))
    area1=side*side
    print("Area of Square is ",area1)

elif choice==2:
    length=float(input("Enter the length of rectangle"))
    breath=float(input("Enter the breath of rectangle"))
    area2=length*breath
    print("Area of Rectangle is ",area2)

elif choice==3:
    radius=float(input("Enter the radius of circle: "))
    area3= 3.14*radius**2
    print("Area of circle is ",area3)

elif choice==4:
    base=float(input("Enter the base of the traingle: "))
    height=float(input("Enter the height of the traingle: "))
    area4=0.5*base*height
    print("Area of triangle is ",area4)

else:
    print("Invalid Error")


#4.Write a programme to check whether the past letter is a vowel or not.

letter=input("Enter any letter")

if letter in"aeiou" or "AEIOU":
    print("letter is vowel")
else:
    print("letter is not a vowel")


#5.Write a programme to cheque if a number is a single digit number two digit
#number and so on up to 5 digit number.

num = int(input("Enter up to 5 digit numbers: "))

if num>=0 and num<=9:
    print("it is one digit number")
elif num>=10 and num<=99:
    print("It is 2 digit number")
elif num>=100 and num<=999:
    print("It is 3 digit number")
elif num>=1000 and num<=9999:
    print("It is 4 digit number")
elif num>=10000 and num<=99999:
    print("It is 5 digit number")
else:
    print("invalid error")

