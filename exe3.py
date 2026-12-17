try:

    num1=int(input("Enter your number:"))
    num2=int(input("Enter your number:"))
    ans=num1/num2
    print(ans)
except ZeroDivisionError:
    print("The denominator cannot be 0 ")
except ValueError:
    print("invalid input")
finally:
   
        print("thank you")