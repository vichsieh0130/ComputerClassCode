num:str = input()
lenth:int = len(num) # start from [lenth-1]
A = 0
B = 0
for i in range(lenth-1, -1, -2):
    A += int(num[i])
for j in range(lenth-2, -1, -2):
    B += int(num[j])
print(A-B if A>B else B-A)
