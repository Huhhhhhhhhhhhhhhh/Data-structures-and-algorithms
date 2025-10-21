from hash_table import HashSet, HashMap
from prime_generator import get_next_size

class DynamicHashSet(HashSet):
    def __init__(self, collision_type, params):
        super().__init__(collision_type, params)
        
    def rehash(self):
        # IMPLEMENT THIS FUNCTION
        new_table_size = get_next_size(self.table_size)
        if self.collision_type != "Double":
            self.params[3]=new_table_size
        else:
            self.params[1]=new_table_size
        new_hash_set = HashSet(self.collision_type, self.params)
        
        for slot in self.table:
            new_hash_set.insert(slot)

        self.table = new_hash_set.table
        self.table_size = new_table_size

        pass
        
    def insert(self, x):
        # YOU DO NOT NEED TO MODIFY THIS
        super().insert(x)
        
        if self.get_load() >= 0.5:
            self.rehash()
            
            
class DynamicHashMap(HashMap):
    def __init__(self, collision_type, params):
        super().__init__(collision_type, params)
        
    def rehash(self):
        # IMPLEMENT THIS FUNCTION
        new_table_size = get_next_size(self.table_size)
        if self.collision_type != "Double":
            self.params[3]=new_table_size
        else:
            self.params[1]=new_table_size
        new_hash_map = HashMap(self.collision_type, self.params)
        for slot in self.table:
            new_hash_map.insert(slot)
        self.table=new_hash_map.table
        self.table_size=new_table_size

        pass
        
    def insert(self, key):
        # YOU DO NOT NEED TO MODIFY THIS
        super().insert(key)
        
        if self.get_load() >= 0.5:
            self.rehash()