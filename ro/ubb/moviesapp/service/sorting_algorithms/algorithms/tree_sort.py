from ro.ubb.moviesapp.service.sorting_algorithms.generic_sort import GenericSort


class TreeSort(GenericSort):
    def __init__(self, col, key=None, reverse=False):
        super().__init__(col, key, reverse)

    class TreeNode:
        def __init__(self, val):
            self.val = val
            self.left = None
            self.right = None

    def insert(self, root, key):
        if root is None:
            return self.TreeNode(key)

        if self._in_order(key, root.val, eq=False):
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        return root

    def inorder_traversal(self, root, res):
        if root:
            self.inorder_traversal(root.left, res)
            res.append(root.val)
            self.inorder_traversal(root.right, res)

    def sort(self):
        if not self.col:
            return self.col

        root = None
        for key in self.col:
            root = self.insert(root, key)

        sorted_list = []
        self.inorder_traversal(root, sorted_list)

        if self.reverse:
            sorted_list.reverse()

        self.__col = sorted_list