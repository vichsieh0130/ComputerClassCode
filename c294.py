n = [0]*3
tmp = input().split()
n[0] = int(tmp[0])
n[1] = int(tmp[1])
n[2] = int(tmp[2])
n.sort()

print(*n)
    
if n[0]+n[1] <= n[2]:
    print("No")
elif n[0]**2 + n[1]**2 < n[2]**2:
    print("Obtuse")
elif n[0]**2 + n[1]**2 == n[2]**2:
    print("Right")
else:
    print("Acute")

