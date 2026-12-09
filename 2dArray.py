a = [[3, 5, 4, 7, 9],
     [6, 3, 5, 1, 2],
     [17, 5, 3, 9, 10]]

print(a)
print(a[0][4])
print(a[2][2])

print("====================")
for i in range(3): # 0 1 2 
    for j in range(5): # 0 1 2 3 4
        if a[i][j] <  10:print("", a[i][j], end = " ")
        if a[i][j] >= 10:print(a[i][j], end = " ")
    print()

print("====================")
for i in range(3):
    for j in range(5):
        print(f"{a[i][j]:3d}", end = " ") #3d:固定長度為3
    print()

print("=======各列和=======")
for i in range(3):
    y = 0
    for j in range(5):
        y += a[i][j]
    print(f"第 {i+1} 列的和 = {y}")

print("=====中垂線對稱=====")
for i in range(3):
    for j in range(5//2):
        t = a[i][j]
        a[i][j] = a[i][4-j]
        a[i][4-j] = t
        
for i in range(3):
    for j in range(5):
        print(f"{a[i][j]:3d}", end = " ") #3d:固定長度為3
    print()
print("=======點對稱=======")

for i in range(3//2):
    t = a[i]
    a[i] = a[2-i]
    a[2-i] = t

for i in range(3):
    for j in range(5):
        print(f"{a[i][j]:3d}", end = " ") #3d:固定長度為3
    print()
print("====================")

    








                
