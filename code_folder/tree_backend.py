class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
class BinarySearchTree:
    def __init__(self):
        self.root = None
    # INSERT
    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value)
            return
        self._insert(self.root, value)
    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert(node.right, value)
    # SEARCH
    def search(self, value):
        current = self.root

        while current:
            if value == current.value:
                return True
            elif value < current.value:
                current = current.left
            else:
                current = current.right

        return False

    # FIND MINIMUM VALUE
    def _find_min(self, node):
        while node.left:
            node = node.left
        return node

    # DELETE
    def delete(self, value):
        self.root = self._delete(self.root, value)

    def _delete(self, node, value):
        if node is None:
            return None

        if value < node.value:
            node.left = self._delete(node.left, value)

        elif value > node.value:
            node.right = self._delete(node.right, value)

        else:
            # Case 1: No child
            if node.left is None and node.right is None:
                return None

            # Case 2: One child
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            # Case 3: Two children
            successor = self._find_min(node.right)
            node.value = successor.value
            node.right = self._delete(node.right, successor.value)

        return node

    # INORDER: Left, Root, Right
    def inorder(self):
        result = []

        def traverse(node):
            if node:
                traverse(node.left)
                result.append(node.value)
                traverse(node.right)

        traverse(self.root)
        return result

    # PREORDER: Root, Left, Right
    def preorder(self):
        result = []

        def traverse(node):
            if node:
                result.append(node.value)
                traverse(node.left)
                traverse(node.right)

        traverse(self.root)
        return result

    # POSTORDER: Left, Right, Root
    def postorder(self):
        result = []

        def traverse(node):
            if node:
                traverse(node.left)
                traverse(node.right)
                result.append(node.value)

        traverse(self.root)
        return result

    # CONVERT TREE INTO JSON FORMAT
    def get_tree(self):
        def build(node):
            if node is None:
                return None

            return {
                "value": node.value,
                "left": build(node.left),
                "right": build(node.right)
            }

        return build(self.root)

    # CLEAR TREE
    def clear(self):
        self.root = None