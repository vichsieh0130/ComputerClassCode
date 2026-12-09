def f2(a, b):
    while a%b != 0:
        c = a%b
        a = b
        b = c
    return b
def f3(a, b):
    print(f"a = {a}, b = {b}")
    c = a % b
    print(f"c = {c}")
    if c == 0:
        print(f"QQ = {b}")
        return b(f"(x, y) = {f2(x, y)}")
    else:return f3(b, c)
def fac(n):
    if n==0:return 1
    else: return n*fac(n-1)

def fib(n):
    if n==1 or n==2:return 1
    else:return fib(n-1) + fib(n-2)
     
x = int(input("x = "))
y = int(input("y = "))
print(f"(x, y) = {f3(x, y)}")
print(fac(6))
