dp = [0]*50
dp[1] = 1
dp[2] = 1
for i in range(3, 50):
    dp[i] = dp[i-1]+dp[i-2]
    print(dp[i]/dp[i-1])
'''
        陣列版
======================
        遞迴版
'''
def fib(n):
    if n==1 or n==2:return 1
    else:return fib(n-2)+fib(n-1)
for i in range(1, 11):
    print(fib(i), end = ", ")
