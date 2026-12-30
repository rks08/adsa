
class Node:
    def __init__(self, k):
        self.key, self.left, self.right, self.h = k, None, None, 1

class AVL:
    def height(self, r):
        return r.h if r else 0

    def rotate(self, r, right):
        x = r.left if right else r.right
        t = x.right if right else x.left
        if right:
            x.right, r.left = r, t
        else:
            x.left, r.right = r, t
        r.h = 1 + max(self.height(r.left), self.height(r.right))
        x.h = 1 + max(self.height(x.left), self.height(x.right))
        return x

    def insert(self, r, k):
        if not r:
            return Node(k)
        if k < r.key:
            r.left = self.insert(r.left, k)
        else:
            r.right = self.insert(r.right, k)

        r.h = 1 + max(self.height(r.left), self.height(r.right))
        b = self.height(r.left) - self.height(r.right)

        if b > 1:
            if k > r.left.key:
                r.left = self.rotate(r.left, False)
            return self.rotate(r, True)

        if b < -1:
            if k < r.right.key:
                r.right = self.rotate(r.right, True)
            return self.rotate(r, False)

        return r

    def inorder(self, r):
        if r:
            self.inorder(r.left)
            print(r.key, end=" ")
            self.inorder(r.right)


avl = AVL()
root = None
values = list(map(int, input("Enter elements: ").split()))

for k in values:
    root = avl.insert(root, k)

print("Inorder Traversal of AVL Tree:", end=" ")
avl.inorder(root)
