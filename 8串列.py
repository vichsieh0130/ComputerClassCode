print("10220謝曜宇 串列")
s = [10, 22, 13, 45, 45, 56, 37, 28, 19, 10, 5, 2]
print("一月營業額", s[0]) #串列[索引->0開始]
#春季營業額 3 4 5 -> 2 3 4
spr = 0
for i in range(2, 5): # 2 3 4
    print(i+1, "月:", s[i])
    spr += s[i]
print("春 :", spr)
#夏季營業額 6 7 8
smm = 0
for i in range(5, 8): # 5 6 7
    print(i+1, "月:", s[i])
    smm += s[i]
print("夏 :", smm)
#秋季營業額 9 10 11
aut = 0
for i in range(8, 11): # 8 9 10
    print(i+1, "月:", s[i])
    aut += s[i]
print("秋 :", aut)
#冬季營業額 12 1 2 -> 11 0 1
win = 0
for i in range(11, 14):
    print(i%12+1, "月:", s[i%12])
    win += s[i%12]
print("冬 :", win)
