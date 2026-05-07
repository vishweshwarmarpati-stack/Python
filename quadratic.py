a=float(input("Enter value of A:"))
b=float(input("Enter value of B:"))
c=float(input("Enter value of C:"))
D=(b*b)-(4*a*c)
if(D>=0):
    print("Roots are:",(-b+D)/(2*a),(-b-D)/(2*a))
else:
    print("Roots are imaginary")