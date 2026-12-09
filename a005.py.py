n = int(input())
A = []
for _ in range(n):
    A.append(list(map(int, input().split())))
for i in A:
    m = i[1] - i[0]
    f = True
    for j in range(1, len(i)-1):
        if i[j+1] - i[j] != m:
            f = False
        else:pass
    if f:
        i.append(i[len(i)-1]*2-i[len(i)-2])
    else:
        i.append(int((i[len(i)-1]**2)/i[len(i)-2]))
    print(*i)
