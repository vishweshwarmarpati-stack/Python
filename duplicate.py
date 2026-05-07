#FINDING DUPLICATES
def find_duplicates(lst):
    seen=set()
    duplicates=set()

    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return duplicates

numbers=[1,2,3,4,2,3,5,6,1]
print(find_duplicates(numbers))

#REMOVING DUPLICATES WHILE MAINTAINING THE ORDER
def remove_duplicates(lst):
    return list(dict.fromkeys(lst))
#USING DICTIONARY KEYS TO MAINTAIN ORDER

numbers=[1,2,2,3,4,4,5]
print(remove_duplicates(numbers))

