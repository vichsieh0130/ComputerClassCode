#lenth = 10
ID = input()
tab = {"A":10, "B":11, "C":12, "D":13, "E":14, "F":15,
       "G":16, "H":17, "I":34, "J":18, "K":19, "L":20,
       "M":21, "N":22, "O":35, "P":23, "Q":24, "R":25,
       "S":26, "T":27, "U":28, "V":29, "W":32, "X":30,
       "Y":31, "Z":33}
step2 = tab[ID[0]]
step2 = (step2%10)*9+int(step2/10)
step3 = 0
for i in range(8):
    step3 += (i+1)*int(ID[8-i])
res = int(ID[9]) + step2  + step3
if (res)%10:
    print("fake")
else:
    print("real")
