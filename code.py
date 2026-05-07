data =[]
while True:
    print("\n1.Create")
    print("2. Read")
    print("3. Update")
    print("4 Delete")
    print("5. Exit")

    choice = int(input("Enter choice:"))

    if choice==1:
        val=input("Enter value:")
        data.append(val)
        print("Value added")

    elif choice==2:
        print("Data:",data)
    
    elif choice ==3:
        index=int(input("Enter index to update:"))
        val=input("Enter new value")
        data[index]=val
        print("Updated list:",data)

    elif choice ==4:
        val=input("Enter value to delete")
        data.remove(val)
        print("After deletion:",data)

    elif choice==5:
        print("Program Ended")
        break
    
    else:
        print("Invalid choice")