my_dict={"name":"Vishweshwar","age": 18,"City":"Hyderabad"}
#LOOPS IN DICTIONARY
for key, value in my_dict.items():
    print(key, ":", value)

#CHECK IF KEY EXISTS
if "name" in my_dict:
    print("Key exists!")


#DICTIONARY WITH DEFAULT VALUES
keys=["name","age","city"]
default_value="Unknown"
new_dict=dict.fromkeys(keys,default_value)
print(new_dict)

#MERGE TWO DICTIONARIES
dict1={"a":1,"b":2}
dict2={"c":3,"d":4}
dict1.update(dict2)
print(dict1)

#CONVERTING LIST INTO DICTIONARY
keys=["name","age","city"]
values=["Bob",30,"London"]
combined_dict=dict(zip(keys,values))
print(combined_dict)

#UPDATING DICTIONARY
student={"id":101,"name":"Ali","marks":85}
student["marks"]=90
print("After updation :",student)

#DELETING KEYS
del student["id"]
print("After delete :",student)




