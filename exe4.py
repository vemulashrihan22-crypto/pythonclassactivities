try:
    a,b=eval(input("enter you number ;"))
    ans=a/b
    print(ans)
except SyntaxError:
    print("enetr the numbers seperated by comma's ")