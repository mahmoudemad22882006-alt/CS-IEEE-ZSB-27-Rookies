t= int (input("Enter the number of test cases: "))

while t>0:
    t=t-1
    char=input("Enter a character: ")
    if char in ['c', 'o', 'd', 'e', 'f', 'o', 'r', 'c', 'e', 's']:
        print("YES")
    else:
        print("NO")    