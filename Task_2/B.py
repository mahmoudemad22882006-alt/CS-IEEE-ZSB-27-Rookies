st = input()

if st.isupper() or st[1:].isupper() or len(st) == 1:
    print(st.swapcase())
else:
    print(st)     
    

    