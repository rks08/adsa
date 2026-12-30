
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)
        return root

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.key, end=" ")
            self.inorder(root.right)

    def search(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self.search(root.left, key)
        return self.search(root.right, key)


bst = BST()
root = None

values = list(map(int, input("Enter elements: ").split()))

for val in values:
    root = bst.insert(root, val)

print("Inorder Traversal of BST:", end=" ")
bst.inorder(root)

key = int(input("\nEnter key to search: "))

if bst.search(root, key):
    print("Key", key, "Found in BST")
else:
    print("Key", key, "Not Found in BST")
