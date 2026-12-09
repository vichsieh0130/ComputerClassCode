def f2(a, b):
    while a%b != 0:
        c = a%b
        a = b
        b = c
    return b
print(f2(169, 52))
