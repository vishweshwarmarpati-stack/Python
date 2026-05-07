def myPow(x, n):
    if n == 0:
        return 1
    if n <0:
        return 1/ myPow(x, -n)
    if n%2 == 0:
        return myPow(x*x, n//2)                 #Doing like this for quick runtime[Olog(n)]
    else:
        return x * myPow(x, n-1)
    
    #INPUT

x=float(input("Enter value of x: "))
n=int(input("Enter value of n: "))
 
result = myPow(x, n)
print("Result =", result)