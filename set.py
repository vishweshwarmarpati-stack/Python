my_set={1,2,3,4,5}
my_set.add(6)
print(my_set)
A={1,2,3,4,}
B={3,4,5,6}
#UNION
print(A|B)
print(A.union(B))
#INTERSECTION
print(A&B)
print(A.intersection(B))
#DIFFERENCE
print(A-B)
print(A.difference(B))
#SYMMETRIC DIFFERENCE(EITHER IN A OR B BUT NOT IN BOTH)
print(A^B)
print(A.symmetric_difference(B))

my_set={1,2,3,4,5}
my_set.add(6)
print(my_set)
A={1,2,3,4,5}
B={3,4,5,6}
#UNION
print(A|B)
print(A.union(B))
#INTERSECTION
print(A&B)
print(A.intersection(B))
#DIFFERENCE
print(A-B)
print(A.difference(B))
#SYMMETRIC DIFFERENCE(EITHER IN A OR B BUT NOT IN BOTH)
print(A^B)
print(A.symmetric_difference(B))

#REPEATING ONLY ONCE
numbers=[1,2,3,4,4,5]
unique_numbers=set(numbers)
print(unique_numbers)

#SUBSET AND SUPERSET
A={1,2,3}
B={1,2,3,4,5}
print(A.issubset(B))#OUTPUT:TRUE
print(B.issuperset(A))#OUTPUT:TRUE

#SET OPERATIONS ON STRINGS
s1="Hello"
s2="World"
set1=set(s1)
set2=set(s2)
#UNIQUE CHARACTERS(REMOVING DUPLICATES)
print(set1|set2)
#COMMON CHARACTERS
print(set1&set2)
#CHAR IN S1 BUT NOT S2
print(set1-set2)



#Set is only accessed only by running a loop through it
#For deleting we need to use discard()

