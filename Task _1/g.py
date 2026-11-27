h, w = map(int, input().split())

r1 = 0
c1 = 0
r2 = 0
c2 = 0
found_first = False

row = 0
while row < h:
    line = input().strip()
    col = 0
    while col < w:
        if line[col] == "o":
            if not found_first:
                r1 = row
                c1 = col
                found_first = True
            else:
                r2 = row
                c2 = col
        col = col + 1
    row = row + 1

ans = abs(r1 - r2) + abs(c1 - c2)
print(ans)