list=[10,20,30,40,50]
for i in range(len(list)):
    if list[i]>25:
        list.insert(i,25)
        break

for i in range(len(list)):
    if list[i]>5:
        list.insert(i,5)
        break
list.insert(len(list),55)


print(list)