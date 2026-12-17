my_dict={"a":10,"b":20,"c":30,"d":30,"c":40}
new_dict={}
for key,value in my_dict.items():
    if value not in new_dict.values():
        new_dict[key] = value
print(new_dict)