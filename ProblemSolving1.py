"""1. Write a programme to display a person's age name and address
in three different lines.
2. Write a programme to swap two variables.
3. Write a programme to convert a float into integer.
4. Write a programme to take details from a student for id card and
then print it in different lines.
5. Write a programme to take an user input as integer then convert to float."""


#1.Write a programme to display a person's age name and address
#in three different lines.
name="Jasbeer Singh Saini"
age=int(22)
address="Ghatkopar West, Mumbai"

print("\n",name,"\n",age, "\n",address)

#2. Write a programme to swap two variables.

x=12
y=13
print(x)
print(y)
temp=x
x=y
y=temp
print(x)
print(y)

#3. Write a programme to convert a float into integer.

x=1.678
print(x)
x=int(x)
print(x)


#4. Write a programme to take details from a student for id card and
#then print it in different lines.


name=input("Enter your name: ")
age=int(input("Enter your age: "))
gender=input("Enter your gender: ")

print(name)
print(age)
print(gender)

#5. Write a programme to take an user input as integer then convert to float.

x=int(input("Enter given integer to convert it into float: "))
x=float(x)
print(x)
