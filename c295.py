# 輸入 n m
s = list(map(int, input().split()))
n = s[0]
m = s[1]

arr = [] # 二維串列
amax = [] # 所有列最大值
s = 0 # 最大和
factor = [] # 因數

# 輸入二維串列
for _ in range(n):
    arr.append(list(map(int, input().split())))

# 尋找最大值
for i in range(n):
    maxi = 0 #當列最大值
    for j in range(m):
        if arr[i][j] > maxi:
            maxi = arr[i][j]
    amax.append(maxi)
    s += maxi # 加上最大值
for i in amax:
    if not(s%i):
        factor.append(i) # 加入最大和在所有列最大值中的因數
print(s)
print(-1) if len(factor)==0 else print(*factor) # 如果無因數則輸出-1