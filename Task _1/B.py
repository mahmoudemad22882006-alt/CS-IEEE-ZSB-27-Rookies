n= int (input("Enter a number Of questions: "))
sum=0
while n>0:
    n=n-1
    
    x= int (input("Enter Case "))
    y= int (input("Enter Case "))
    z= int (input("Enter Case "))
    if (x+y+z) >=2:
        sum+=1
        print("Enter Another Case")

print("your sol is :",sum)
