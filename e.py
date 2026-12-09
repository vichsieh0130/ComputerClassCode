def e(n):
    res = 0
    for i in range(1, n+1):
        res = ((1+1/i)**i)
        if not(i%1000000): print(res)
    print(res)
e(100000000000000000)
