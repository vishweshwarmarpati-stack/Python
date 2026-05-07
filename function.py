def display(name):
    print("Welcome",name)

name=input("Enter your name:")
display(name)

def sum(a,b):
    print("Sum=",a+b)


sum(10,20)

#non-recursive
def factorial(n):
   fact=1
   for i in range(1,n+1):
     fact=fact*i
   return fact

n=int(input("Enter Value of N:"))
print("Factorial=",factorial(n))
#recursive
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)

n=int(input("Enter value of N:"))
print("Factorial=",factorial(n))