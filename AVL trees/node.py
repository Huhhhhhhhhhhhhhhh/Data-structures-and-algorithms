class Node:
    def __init__(self, size, ids=[0], objects=[[]]):
        self.size = size
        self.ids = ids
        self.objects = objects
        self.left = None
        self.right = None
        self.height = 0
        self.bin_info = [[size, []]]

    def add_object(self, obj_size, id,objid):
        if id in self.ids:
            index = self.ids.index(id)
            if index <= len(self.objects):
                if obj_size <= self.size:
                    self.objects[index].append(obj_size)
                    self.size -= obj_size
                    self.bin_info[index][0]-=obj_size
                    self.bin_info[index][1].append(objid)
                    self.objects.append(objid)
    
    def remove_object(self, obj_size, id,objid):
        if id in self.ids:
            index = self.ids.index(id)
            if index < len(self.objects):
                if obj_size in self.objects[index]:
                    self.objects[index].remove(obj_size)
                    self.size += obj_size
                    self.bin_info[index][0]+=obj_size
                    self.bin_info[index][1].remove(id)
                    self.objects.remove(objid)