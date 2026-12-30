
class Node:
    def __init__(self, k):
        self.key, self.color = k, "RED"
        self.left = self.right = self.parent = None

class RBT:
    def __init__(self):
        self.nil = Node(0)
        self.nil.color = "BLACK"
        self.root = self.nil

    def rotate(self, x, left):
        y = x.right if left else x.left
        if left:
            x.right = y.left
            if y.left != self.nil: y.left.parent = x
        else:
            x.left = y.right
            if y.right != self.nil: y.right.parent = x
        y.parent = x.parent
        if not x.parent: self.root = y
        elif x == x.parent.left: x.parent.left = y
        else: x.parent.right = y
        if left: y.left = x
        else: y.right = x
        x.parent = y

    def insert(self, k):
        z, p = Node(k), None
        z.left = z.right = self.nil
        x = self.root
        while x != self.nil:
            p = x
            x = x.left if k < x.key else x.right
        z.parent = p
        if not p: self.root = z
        elif k < p.key: p.left = z
        else: p.right = z

        while z != self.root and z.parent.color == "RED":
            p, g = z.parent, z.parent.parent
            if p == g.left:
                u = g.right
                if u.color == "RED":
                    p.color = u.color = "BLACK"
                    g.color = "RED"
                    z = g
                else:
                    if z == p.right:
                        z = p
                        self.rotate(z, True)
                    z.parent.color = "BLACK"
                    z.parent.parent.color = "RED"
                    self.rotate(z.parent.parent, False)
            else:
                u = g.left
                if u.color == "RED":
                    p.color = u.color = "BLACK"
                    g.color = "RED"
                    z = g
                else:
                    if z == p.left:
                        z = p
                        self.rotate(z, False)
                    z.parent.color = "BLACK"
                    z.parent.parent.color = "RED"
                    self.rotate(z.parent.parent, True)
        self.root.color = "BLACK"

    def inorder(self, r):
        if r != self.nil:
            self.inorder(r.left)
            print(f"{r.key}({r.color})", end=" ")
            self.inorder(r.right)

rbt = RBT()
values = list(map(int, input("Enter elements: ").split()))

for v in values:
    rbt.insert(v)

print("Inorder Traversal:")
rbt.inorder(rbt.root)
