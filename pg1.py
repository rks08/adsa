
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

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
        if root is None:
            return None

        if root.key == key:
            return root

        if key < root.key:
            return self.search(root.left, key)

        return self.search(root.right, key)


# Main Program
bst = BST()
root = None

elements = list(map(int, input("Enter elements (space separated): ").split()))

for val in elements:
    root = bst.insert(root, val)

print("\nInorder Traversal of BST:", end=" ")
bst.inorder(root)

search_key = int(input("\n\nEnter key to search: "))

result = bst.search(root, search_key)

if result:
    print(f"Key {search_key} Found in BST")
else:
    print(f"Key {search_key} Not Found in BST")
