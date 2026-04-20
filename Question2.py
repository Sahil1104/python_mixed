#Swap two numbers without using a third variable.

First_number = int(input("enter the first number "))
Second_number = int(input("enter the second number"))

First_number = First_number + Second_number
Second_number = First_number - Second_number
First_number = First_number - Second_number

print("First number" , First_number)
print("Second Number ", Second_number)