n=int(input("enetr the number of rows:"))
x=1
for i in range(1,n+1):
    for j in range(i):
        print(x,end=' ')
        x=x+1
    print()