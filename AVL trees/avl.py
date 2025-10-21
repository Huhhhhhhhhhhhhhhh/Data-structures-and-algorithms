from node import Node

class AVLTree:
    def __init__(self, compare_function=lambda x, y: x - y):
        self.root = None
        self.comparator = compare_function

    def insert(self, size, ids):
        self.root=self._insertrecursive(self.root,size,ids)
    def _insertrecursive(self, node, size, ids):
        if node is None:
            self.node = Node(size, ids)
            return self.node
 
        if self.comparator(size, node.size) < 0:
            node.left = self._insertrecursive(node.left, size, ids)
        elif self.comparator(size, node.size) > 0:
            node.right = self._insertrecursive(node.right, size, ids)
        else:
            node.ids.append(ids)
            node.objects.append([])
            node.bin_info.append((size,[]))
            return node

        node.height = max(self._height(node.left), self._height(node.right)) + 1
        balance = self._get_balance(node)

        if balance > 1 and self.comparator(size, node.left.size) < 0:
            return self.right_rotate(node)
        if balance < -1 and self.comparator(size, node.right.size) > 0:
            return self.left_rotate(node)
        if balance > 1 and self.comparator(size, node.left.size) > 0:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        if balance < -1 and self.comparator(size, node.right.size) < 0:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)
        return node
    
    def left_rotate(self, x):
        y = x.right
        temp = y.left
        y.left = x
        x.right = temp
        x.height = max(self._height(x.left), self._height(x.right)) + 1
        y.height = max(self._height(y.left), self._height(y.right)) + 1
        return y

    def right_rotate(self, x):
        y = x.left
        temp = y.right
        y.right = x
        x.left = temp
        x.height = max(self._height(x.left), self._height(x.right)) + 1
        y.height = max(self._height(y.left), self._height(y.right)) + 1
        return y

    def _height(self, node):
        if node is None:
            return -1
        return node.height

    def _get_balance(self, node):
        return self._height(node.left) - self._height(node.right)
    
    def delete(self, size):
        self.root = self._deleterecursive(self.root, size)
    def _deleterecursive(self, node, size):
        if node is None:
            return None

        if self.comparator(size, node.size) < 0:
            node.left = self._deleterecursive(node.left, size)
        elif self.comparator(size, node.size) > 0:
            print(size-node.size)
            node.right = self._deleterecursive(node.right, size)
        else:
            print("nooo")
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                # Find the inorder successor
                successor = self._find_min(node.right)
                node.size = successor.size
                node.ids = successor.ids
                node.objects = successor.objects
                node.bin_info = successor.bin_info
                node.right = self._deleterecursive(node.right, successor.size)

        # Update height and balance the tree
        node.height = max(self._height(node.left), self._height(node.right)) + 1
        balance = self._get_balance(node)

        # Perform rotations to balance the tree
        if balance > 1 and self._get_balance(node.left) >= 0:
            return self.right_rotate(node)
        if balance < -1 and self._get_balance(node.right) <= 0:
            return self.left_rotate(node)
        if balance > 1 and self._get_balance(node.left) < 0:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        if balance < -1 and self._get_balance(node.right) > 0:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node
    # def modify_bin_size(self,old_size,new_size,bin_id):
    #     self.delete(old_size)
    #     self.insert(new_size,bin_id)

    def find_max(self, node):
        if node is None:
            return None
        while node.right is not None:
            node = node.right
        return node

    def find_min_big(self, node, size, node_list, is_greatest_id):
        if node is None:
            return node_list
        if size <= node.size:
            node_list.append(node)  # Collect nodes that can fit the size
            node_list = self.find_min_big(node.left, size, node_list, is_greatest_id)
        if size > node.size:
            node_list = self.find_min_big(node.right, size, node_list, is_greatest_id)

        return node_list
    def find(self, bin_id):
        return self._find_recursive(self.root, bin_id)

    def _find_recursive(self, node, bin_id):
        if node is None:
            return None  
        if [bin_id] in node.ids:
            return node
        left_result = self._find_recursive(node.left, bin_id)
        if left_result is not None:
            return left_result  
        return self._find_recursive(node.right, bin_id)
    # def _find_min(self, node):
    #     if node is None:
    #         return None
    #     while node.left is not None:
    #         node = node.left
    #     return node
    
# avl=AVLTree()
# avl.insert(10,[[11]])
# avl.insert(15,[[12]])
# avl.insert(20,[[13]])
# print(avl.root.ids)
# avl.delete(20)
# print(avl.root.ids)
# avl.insert(14,[[13]])
# print(avl.root.ids)