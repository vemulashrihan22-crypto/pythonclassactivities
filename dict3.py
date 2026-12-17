test_dict={"codingal":2,"is":3,"best":2,"for":3,"coding":1}
k=int(input())
res=0
for key in test_dict:
    if test_dict[key]==k:
        res=res+1
print("that number appears",res,"amount of times")
print(test_dict.get("best","not found"))