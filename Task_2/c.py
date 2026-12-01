t=int(input())

while t>0:
    t-=1
    st=input()
    if len(st)>10:
       print(st[0]+str(len(st)-2)+st[-1])
    else:
       print(st)