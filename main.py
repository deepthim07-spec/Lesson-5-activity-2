sp=int(input("Enter the selling price: "))
cp=int(input("Enter the cost price: "))
if sp>cp:
    pt=sp-cp
    print("The profit is",pt)
else:
    print("No profit")