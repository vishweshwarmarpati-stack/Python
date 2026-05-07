lst=[10,20,30,40,50,60]
result=[]
for i,val in enumerate(lst):
    if val>25:
        result.append(i)
    
print(result)