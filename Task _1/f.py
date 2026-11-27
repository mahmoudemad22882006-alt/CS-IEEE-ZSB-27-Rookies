N=int(input("enter the numper"))
if N>=100 and N<=999:
    last_2dig = N%100
    if last_2dig<10:
        last_2dig = "0" + str(last_2dig)
    print(last_2dig)
