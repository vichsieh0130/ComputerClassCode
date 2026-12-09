n = int(input())
tmp = input().split()
grades = [0]*n
for i in range(n):
    grades[i] = int(tmp[i])
grades.sort()
print(*(grades))
all_p = True
all_f = True
p_min = 100
f_max = 0

for g in grades:
    if g < 60:
        all_p = False
        if g > f_max:f_max=g
    if g >= 60:
        all_f = False
        if g < p_min:p_min=g

if all_p:
    print("best case")
else:
    print(f_max)
if all_f:
    print("worst case")
else:
    print(p_min)
