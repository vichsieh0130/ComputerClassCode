print("10220謝曜宇")
s = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
n = 0 # 找了幾次
key = int(input())
L = 0
R = len(s)-1
flag = 0
while L<=R:
    if key < s[L] or key > s[R]:
        print("超出範圍")
        break
    n += 1
    M = (L+R)//2
    print("L:", L, "R:", R, "M:", M)
    if key == s[M]:
        print("找了", n, "次")
        print(s[M], "在第", M+1, "項")
        flag = 1
        break
    elif key > s[M]:
        L = M+1
    else:
        R = M-1
    
if not flag:
    print("找不到")
print("L:", L, "R:", R, "共找", n, "次")
