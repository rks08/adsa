
class FibNode:
    def __init__(self, k):
        self.key = k
        self.left = self.right = self

class FibHeap:
    def __init__(self):
        self.min = None

    def insert(self, node):
        if not self.min:
            self.min = node
        else:
            node.left = self.min
            node.right = self.min.right
            self.min.right.left = node
            self.min.right = node
            if node.key < self.min.key:
                self.min = node

    def get_min(self):
        return self.min.key if self.min else None

h = FibHeap()
values = list(map(int, input("Enter elements: ").split()))

for v in values:
    h.insert(FibNode(v))

print("Minimum Element in Fibonacci Heap:", h.get_min())
