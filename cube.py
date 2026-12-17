def cube(n):
    return n*n*n
def div(n):
   if n%3==0:
       return cube(n)
   else:
      print("it is not divisible by 3")
number=int(input("enter the number"))
print("Ans=",div(number))