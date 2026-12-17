mc=input("do you have a medical conditon Y or N: ")
if mc=='Y'or mc=='y':
    print("you are allowed to take the exam")
elif mc=='N'or mc=='n':
    ap=float(input("enter your attendance percentage:"))
    if ap>75:
        print("you are allowed to take the exam")
    else:
        print("leave")
else:
    print("invalid inupt press Y or N:")

