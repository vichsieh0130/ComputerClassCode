
def f2(x):
    return x*x

def f3(x):
    y = x*x + x + 1
    k = y
    return k # local(k_f3)

def f4():
    k = 100
    k = k+10 # local(k_f4)

def f5():
    global k
    k += 50  # global(k_main)


k = 10 # k_main
print(f2(5))
print(f2(-5))
print(f3(2))
print(k)
f4() # 區域變數(local)不影響主程式
print(k)
f5() # 全局變數(global)影響主程式
print(k)
