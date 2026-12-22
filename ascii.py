s1 = input()
n = len(s1)
# ascii
A = 0 # number [48, 57]
B = 0 # capital [65, 90]
C = 0 # lowercase [97, 122]
D = 0 # special

for i in range(n):
    a = ord(s1[i])
    print(s1[i], "->", a, end = "")
    if   48 <= a <= 57:
        A = 1
        print(" Number")
    elif 65 <= a <= 90:
        B = 1
        print(" Capital")
    elif 97 <= a <= 122:
        C = 1
        print(" Lowercase")
    else:
        D = 1
        print(" Special")
print("Password:%d" % (A+B+C+D))

# for i in range(n):
#    print(s1[i], "->", ord(s1[i])) # ord:show ascii

# 相加
s2 = "a"+s1+"1"
print("a"+s1+"1")

s3 = ""
for i in range(n-1, -1, -1): # n-1 ... 1 0
    s3 += s1[i]
print(s3)
