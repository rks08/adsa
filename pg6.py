
from collections import deque

class Node:
    def __init__(self, k):
        self.key, self.left, self.right, self.dist = k, None, None, 0

def merge(a, b):
    if not a: return b
    if not b: return a
    if a.key > b.key: a, b = b, a
    a.right = merge(a.right, b)
    if not a.left or a.left.dist < a.right.dist:
        a.left, a.right = a.right, a.left
    a.dist = 1 + (a.right.dist if a.right else 0)
    return a

def inorder(r):
    if r:
        inorder(r.left)
        print(r.key, end=" ")
        inorder(r.right)

def display(r):
    q = deque([(r, 0)])
    level = 0
    print("\nTree structure:")
    while q:
        n, l = q.popleft()
        if l != level:
            print()
            level = l
        print(n.key, end=" ")
        if n.left: q.append((n.left, l+1))
        if n.right: q.append((n.right, l+1))
    print()

h = None
values = list(map(int, input("Enter elements: ").split()))

for v in values:
    h = merge(h, Node(v))

print("Elements in sorted order:", end=" ")
inorder(h)
display(h)
