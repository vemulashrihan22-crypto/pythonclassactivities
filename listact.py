marks=[]
print(marks)
student_details=[45,"shrihan",97.5]
print(student_details)
print("student name=",student_details[1])
print("student per=",student_details[2])

val=[67,76,677,766,676,767,776,411,41,14,21,12,211,122,212,676,676,676,6767,6767,676]
print("count:",(len(val)))
print("minimum value:",(min(val)))
print("maximum value:",(max(val)))
print("average value:",sum(val)/len(val))
print("total count",sum(val))
print("amount of time 676 appears:",val.count(676))
val.sort()
print("acending order",val)
val.reverse()
print("decending order",val)
fruits=["mango","watermelon","tangerine","pineapple","cantoulope"]
fruits.append("mango")
print(fruits)
fruits.insert(3,"watermelon")
print(fruits)
fruits.remove("pineapple")
print(fruits)
fruits.pop()
print(fruits)