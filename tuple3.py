import random
days=(int(input("how many days:")))
weather=()
for i in range (days):
    v=random.randint(0,1)
    weather=weather+(v,)
print("weather info:/n",weather)
rc=0
sc=0
for i in weather:
    if i==1:
        rc=rc+1
    else:
        sc=sc+1
print("sunny count:",sc)
print("rainy count:",rc)
if rc>sc:
    print("there is more rainy than sunny days")
else:
    print("there is more sunny than rainy days")