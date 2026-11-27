t= int (input("Enter the number of test cases: "))
while t>0:
    t=t-1
    rating=int(input("Enter the rating: "))
    if rating >= 1900:
        print("Division 1")
    elif rating >= 1600:
        print("Division 2")
    elif rating >= 1400:
        print("Division 3")
    else:
        print("Division 4")