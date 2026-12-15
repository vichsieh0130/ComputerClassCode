#前n-1組 每組加1
#最後一組不加只轉
#0代表左 、1代表上 、2代表右 、3代表下 
n = int(input())
direction = int(input())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))

m = n//2
steps = 2
i, j = m, m
# print(i, j)
# print(len(a), len(a[0]))
while steps//2 <= n-1:
    # print(f"steps:{steps}, direction{direction%4}")
    # print(f"movetimes:{(steps//2)}<={(n-1)}")

    match direction%4:
        case 0:
            for _ in range((steps//2)):
                print(a[i][j], end = "")
                i, j = i, j-1
            steps += 1
            direction += 1
        case 1:
            for _ in range((steps//2)):
                print(a[i][j], end = "")
                i, j = i-1, j
            steps += 1
            direction += 1
        case 2:
            for _ in range((steps//2)):
                print(a[i][j], end = "")
                i, j = i, j+1
            steps += 1
            direction += 1
        case 3:
            for _ in range((steps//2)):
                print(a[i][j], end = "")
                i, j = i+1, j
            steps += 1
            direction += 1
        case _:    
            pass
    # print()
match direction%4:
    case 0:
        for _ in range(n):
            print(a[i][j], end = "")                    
            i, j = i, j-1
        steps += 1
        direction += 1
    case 1:
        for _ in range(n):        
            print(a[i][j], end = "")
            i, j = i-1, j
        steps += 1
        direction += 1
    case 2:
        for _ in range(n):
            print(a[i][j], end = "")
            i, j = i, j+1
        steps += 1
        direction += 1
    case 3:
        for _ in range(n):
            print(a[i][j], end = "")
            i, j = i+1, j
        steps += 1
        direction += 1
    case _:    
        pass