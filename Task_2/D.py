N = int(input())

prev=[1]
print(*prev)

for i in range (N-1):
    curr=[1]
    for j in range (1, len(prev)):
        curr.append(prev[j-1]+prev[j])
    curr.append(1)
    print(*curr)
    prev = curr