x = [0]*3
tmp = input().split()
a = bool(int(tmp[0]))
b = bool(int(tmp[1]))
c = bool(int(tmp[2]))
flag = 0
# def xor(a, b):
#     if (a and b) == (a or b):
#        return False
#     return True
if c == (a and b):
    flag = 1
    print("AND")
if c == (a or b):
    flag = 1
    print("OR")
if c != ((a and b)==(a or b)):
    flag = 1
    print("XOR")
if not(flag):
    print("IMPOSSIBLE")
