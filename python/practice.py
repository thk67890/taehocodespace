#pop and push LIFA
stack = [3,4,5]
stack.append(6)
stack.append(7)

print(stack)

stack.pop()
print(stack)

stack.pop()
print(stack)

from collections import deque
queue = deque(["Eric","John","Michael"])
queue.append("Terry")
print(queue)
queue.append("Graham")
print(queue)
queue.popleft()
print(queue)
queue.popleft()
print(queue)