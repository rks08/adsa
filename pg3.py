
class Node:
    def __init__(self, t, leaf=True):
        self.keys, self.children, self.leaf = [], [], leaf

class BTree:
    def __init__(self, t):
        self.t = t
        self.root = Node(t)

    def split(self, p, i):
        t, y = self.t, p.children[i]
        z = Node(t, y.leaf)
        p.keys.insert(i, y.keys[t-1])
        p.children.insert(i+1, z)
        z.keys, y.keys = y.keys[t:], y.keys[:t-1]
        if not y.leaf:
            z.children, y.children = y.children[t:], y.children[:t]

    def insert(self, k):
        r = self.root
        if len(r.keys) == 2*self.t-1:
            s = Node(self.t, False)
            s.children.append(r)
            self.root = s
            self.split(s, 0)
        self.add(self.root, k)

    def add(self, r, k):
        i = len(r.keys)-1
        if r.leaf:
            r.keys.append(k)
            while i >= 0 and k < r.keys[i]:
                r.keys[i+1] = r.keys[i]
                i -= 1
            r.keys[i+1] = k
        else:
            while i >= 0 and k < r.keys[i]:
                i -= 1
            i += 1
            if len(r.children[i].keys) == 2*self.t-1:
                self.split(r, i)
                if k > r.keys[i]:
                    i += 1
            self.add(r.children[i], k)

    def traverse(self, r=None):
        r = r or self.root
        for i, k in enumerate(r.keys):
            if not r.leaf:
                self.traverse(r.children[i])
            print(k, end=" ")
        if not r.leaf:
            self.traverse(r.children[-1])


b = BTree(3)
values = list(map(int, input("Enter elements: ").split()))

for v in values:
    b.insert(v)

print("B-Tree traversal:", end=" ")
b.traverse()
