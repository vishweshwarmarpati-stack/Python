marks = int(input("Enter Your Marks: "))

if marks > 90:
    print("Grade : A")
elif marks >= 80 and marks <= 90:
    print("Grade : B")
elif marks >= 70 and marks < 80:
    print("Grade : C")
elif(marks>=60 and marks<50):
    print("Grade :'D'")
else:
    print("Fail")
    