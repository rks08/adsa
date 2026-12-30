
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    def height(self, r):
        return r.height if r else 0

    def balance(self, r):
        return self.height(r.left) - self.height(r.right)

    def rightRotate(self, y):
        x = y.left
        y.left = x.right
        x.right = y
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        x.height = 1 + max(self.height(x.left), self.height(x.right))
        return x

    def leftRotate(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        x.height = 1 + max(self.height(x.left), self.height(x.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        return y

    def insert(self, r, key):
        if not r:
            return Node(key)

        if key < r.key:
            r.left = self.insert(r.left, key)
        else:
            r.right = self.insert(r.right, key)

        r.height = 1 + max(self.height(r.left), self.height(r.right))
        b = self.balance(r)

        if b > 1 and key < r.left.key:
            return self.rightRotate(r)
        if b < -1 and key > r.right.key:
            return self.leftRotate(r)
        if b > 1 and key > r.left.key:
            r.left = self.leftRotate(r.left)
            return self.rightRotate(r)
        if b < -1 and key < r.right.key:
            r.right = self.rightRotate(r.right)
            return self.leftRotate(r)

        return r

    def inorder(self, r):
        if r:
            self.inorder(r.left)
            print(r.key, end=" ")
            self.inorder(r.right)


avl = AVLTree()
root = None

values = list(map(int, input("Enter elements: ").split()))

for val in values:
    root = avl.insert(root, val)

print("Inorder Traversal of AVL Tree:", end=" ")
avl.inorder(root)
