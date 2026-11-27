weight=int(input("Enter the weight in kilograms: "))
if weight>0 and weight<=100:
    if weight%2==0:
        print("YES")
    else:
        print("NO")
else:
    print("Invalid weight")        