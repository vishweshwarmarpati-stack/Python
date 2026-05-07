a=int(input("Enter any perfect sqaure number:"))
b=a**0.5
temp = b
temp = temp//1
if(b==temp):
    print(f"{a} is a perfect square")
else:
    print(f"{a} is not a perfect square")