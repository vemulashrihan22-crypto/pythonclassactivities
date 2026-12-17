def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multi(a,b):
    return a*b
x=int(input("enter your number:"))
y=int(input("enter your number:"))
print(" press 1 for addition 2 for subtraction and 3 for multiplacation.")
choice=int(input())
if choice==1:
    print("sum =",add(x,y))
elif choice==2:
    print("difference=",sub(x,y))
elif choice==3:
    print("product=",multi(x,y))



