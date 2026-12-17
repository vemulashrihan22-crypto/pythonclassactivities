uc=int(input("enter your units used:"))
if uc<50:
    amounts=uc*2.60+25
elif uc>=50 and uc<100:
    amounts=uc*3.25+35
elif uc>=100 and uc<200:
    amounts=uc*5.26+45
else:
    amounts=uc*8.45+75
print("amount is =",amounts)
    
