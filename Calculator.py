def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multi(a,b):
    return a-b
def devi(a,b):
    return a*b

choice=input("enter 1 add,2 sub,3 multi,4 devi")
num1=("enter first number")
num2=("enter second number")

if choice=="1":
    print("sum is", add(num1,num2))
elif choice=="2":
    print("minus is", sub(num1,num2))
elif choice=="3":
    print("multi is", multi(num1,num2))
elif choice=="4":
    print("divide is", devi(num1,num2))
else:
    print("invalid")