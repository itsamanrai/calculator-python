#pythoncalculator
import math
def add(x,y):
    sum=x+y
    return sum
def subtract(x,y):
    difference=x-y
    return difference
def multiply(x,y):
    product=x*y
    return product
def divide(x,y):
    quotient=x/y
    return quotient
def poweer(x,y):
    power=math.pow(x,y)
    return power
def logarithm(x,y):
    log=math.log(x,y)
    return log
def 
print("Select operation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
x=float(input("Enter first number:"))
y=float(input("Enter second number:"))
choice=int(input("Enter choice(1/2/3/4):"))
if choice== 1:
    print(x,"+",y,"=",add(x,y))
elif choice== 2:
    print(x,"-",y,"=",subtract(x,y))
elif choice== 3:
    print(x,"*",y,"=",multiply(x,y))
elif choice== 4:
    print(x,"/",y,"=",divide(x,y))
else:   
    print("Invalid input")

