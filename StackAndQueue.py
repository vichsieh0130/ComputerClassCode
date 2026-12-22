def show(stack:list[int|list[int]]):
    print("height :", len(stack))
    print(stack)
    print("-------------")

def clear(stack:list[int|list[int]]):
    while len(stack) > 0:
        stack.pop()
        print(len(stack))
def reverse(stack:list[int|list[int]])-> list[int|list[int]]: 
    result:list[int|list[int]] = []
    while len(stack) > 0:
        result.append(stack.pop())
    return result
stack:list[int|list[int]] = []
stack.append(3) # push 3 -> [3]
stack.append(4) # push 4 -> [3, 4]
stack.append(5) # push 5 -> [3, 4, 5]
show(stack)
tmp = stack.pop() # pop 5 -> [3, 4]
print("Pop : ", tmp)
show(stack)
stack.append(6) # push 6 -> [3, 4, 6]
stack.append(2) # push 2 -> [3, 4, 6, 2]
show(stack)
stack = reverse(stack)
show(stack)
clear(stack)
show(stack)
queue:list[int|list[int]] = []
queue.append([1, 2, 5]) # push -> [[1, 2, 5]]
queue.append([3, 3]) # push -> [[1, 2, 5], [3, 3]]
queue.append(2) # push -> [[1, 2, 5], [3, 3], 2]
queue.pop(0) # pop -> [[3, 3], 2]
show(queue)