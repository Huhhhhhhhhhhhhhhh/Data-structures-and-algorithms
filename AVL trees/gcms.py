from bin import Bin
from avl import AVLTree
from object import Object, Color
from exceptions import NoBinFoundException
from node import Node

class GCMS:
    def __init__(self):
        self.bins = AVLTree(compare_function=lambda x, y: x - y)  # AVL tree to store bins by capacity
        self.objects = []

    def add_bin(self, bin_id, capacity):
        new_bin = Bin(bin_id, capacity)
        self.bins.insert(new_bin.capacity, [[bin_id]])

    def add_object(self, object_id, size, color):
        if color == Color.BLUE or color == Color.YELLOW:
            self.add_object_cfa(object_id, size, is_greatest_id=(color == Color.YELLOW))
        elif color == Color.RED or color == Color.GREEN:
            self.add_object_lfa(object_id, size, is_greatest_id=(color == Color.GREEN))
        else:
            raise ValueError("Invalid color")

    # def delete_object(self, object_id):
    #     for bin in self.bins:
    #         if object_id in bin.objects:
    #             bin.objects.remove(object_id)
    #             bin.capacity += size
    #             return True
    #     return False

    def object_info(self, object_id):
        return self.binary_search(self.objects,object_id)

    def bin_info(self, bin_id):
        tofind=self.bins.find(bin_id)
        return (tofind.bin_info[0][0],tofind.bin_info[0][1])


    def add_object_lfa(self, object_id, size, is_greatest_id):
        max_bin = self.bins.find_max(self.bins.root)
        if max_bin.size > size and len(max_bin.ids) <= 1:
            tempsize = max_bin.size
            max_bin.add_object(size, max_bin.ids[0], object_id)
            print("Before deletion:", self.bins.root.ids)  # Debugging output
            self.bins.delete(tempsize)  # This should now return the new root
            print("After deletion:", self.bins.root.ids)  # Debugging output
            self.bins.insert(tempsize - size, max_bin.ids[0])
            print("After insertion:", self.bins.root.ids)  # Debugging output
            self.objects.append(([object_id, max_bin.ids[0]]))
            return
        else:
            if is_greatest_id==True:
                index=0
                maxid=max_bin.ids[0]
                for i in range(1,len(max_bin.ids)):
                    if maxid<max_bin.ids[i]:
                        index=i
                        maxid=max_bin.ids[i]
                tempsize=max_bin.size
                max_bin.add_object(size,max_bin.ids[index],object_id)
                self.bins.modify_bin_size(tempsize,tempsize-size,max_bin.ids[index])
                self.objects.append(([object_id,max_bin.ids[index]]))
            else:
                minid=min(max_bin.ids)
                index=0
                minid=max_bin.ids[0]
                for i in range(1,len(max_bin.ids)):
                    if minid>max_bin.ids[i]:
                        index=i
                        minid=max_bin.ids[i]
                tempsize=max_bin.size
                max_bin.add_object(size,max_bin.ids[index],object_id)
                self.bins.modify_bin_size(tempsize,tempsize-size,max_bin.ids[index])
                self.objects.append(([object_id,max_bin.ids[index]]))


    def add_object_cfa(self, object_id, size, is_greatest_id):
        node_list = self.bins.find_min_big(self.bins.root, size, [], is_greatest_id)
        if not node_list:
            raise NoBinFoundException()
        
        desired_node = node_list[-1]

        if len(desired_node.ids) == 1:
            desired_node.add_object(size, desired_node.ids[0],object_id)
            self.objects.append(([object_id,desired_node.ids[0]]))
        else:
            if is_greatest_id:
                max_id = max(desired_node.ids)
                index = desired_node.ids.index(max_id)
                desired_node.add_object(size, desired_node.ids[index],object_id)
                self.objects.append(([object_id,desired_node.ids[index]]))
            else:
                min_id = min(desired_node.ids)
                index = desired_node.ids.index(min_id)
                desired_node.add_object(size, desired_node.ids[index],object_id)
                self.objects.append(([object_id,desired_node.ids[index]]))
    def binary_search(self, lst, target):
        left, right = 0, len(lst) - 1

        while left <= right:
            mid = (left + right) // 2
            if lst[mid][0] == target:  
                return lst[mid][1] 
            elif lst[mid][0] < target:
                left = mid + 1  
            else:
                right = mid - 1  

        return None