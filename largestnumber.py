num1=int(input("enter the first number"))
num2=int(input("enter the second number"))
num3=int(input("enter the third number"))

if num1>num2 and num1>num3:
    print(f" {num1} is greater than {num2} and {num3} is greater than {num1}")
elif num2>num1 and num2>num3:
    print(f" {num2} is greater than {num3}")
else:
    print(f" {num3} is greater than {num1}")

#logical operator
print(num1==num2)
print(num1>num3)
print(num2>num3)
print(num3>num1)
print(num3>num2)
