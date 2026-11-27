t= int (input("Enter the number of test cases: "))

while t>0:
    t=t-1
    a=int(input("Enter the first number: "))
    b=int(input("Enter the second number: "))
    c=int(input("Enter the third number: "))
    if a+b==c or a+c==b or b+c==a:
        print("YES")
    else: 
        print("NO")    
