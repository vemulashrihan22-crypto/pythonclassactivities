import random
cc=random.randint(1,10)
userchoice=int(input("enter your number from 1,10:"))
if userchoice==cc:
    print("YOU WIN")
else:
    print("HAHA YOU LOST")
    print("computer chose:",cc)

