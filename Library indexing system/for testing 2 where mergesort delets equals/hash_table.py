from prime_generator import get_next_size

class HashTable:
    def __init__(self, collision_type, params):
        '''
        Possible collision_type:
            "Chain"     : Use hashing with chaining
            "Linear"    : Use hashing with linear probing
            "Double"    : Use double hashing
        '''
        if collision_type=="Chain":
            self.collision_type=collision_type
            self.table_size=params[1]
            self.z=params[0]
            self.table=self.table_size*[None]
        elif collision_type=="Linear":
            self.collision_type=collision_type
            self.table_size=params[1]
            self.z=params[0]
            self.table=self.table_size*[None]
        else:
            self.collision_type=collision_type
            self.table_size=params[3]
            self.z=params[0]
            self.z2=params[1]
            self.c2=params[2]
            self.table=self.table_size*[None]
        pass

    def hash(self, string, z, table_size):
        h = 0
        power = 1
        for char in string:
            if len(char)==1:
                h += self.char_to_int(char) * power
                power *= z
        return h % table_size

    def char_to_int(var):
        if var <= 'z':
            return ord(var) - ord('a')
        else:
            return ord(var) - ord('A') + 26

    def hash2(self, string, z2, c2):
            h = 0
            power = 1
            for char in string:
                h += (self.char_to_int(char) * power)
                power *= z2
            return c2-(h%c2)


    def insert(self, x):
        pass
    
    def find(self, key):
        pass
    
    def get_slot(self, key):
        pass
    
    def get_load(self):
        value=0
        for index in range(self.table_size):
            if self.table[index] is not None:
                value+=1
        return (value/self.table_size)
    
    def __str__(self):
        pass
    
    # TO BE USED IN PART 2 (DYNAMIC HASH TABLE)
    def rehash(self):
        pass
    
# IMPLEMENT ALL FUNCTIONS FOR CLASSES BELOW
# IF YOU HAVE IMPLEMENTED A FUNCTION IN HashTable ITSELF, 
# YOU WOULD NOT NEED TO WRITE IT TWICE
    
class HashSet(HashTable):
    def __init__(self, collision_type, params):
        super().__init__(collision_type, params)
        pass
    
    def insert(self, key):
        index = self.hash(key, self.z, self.table_size)

        if self.collision_type == "Chain":
            if self.table[index] is None:
                self.table[index]=[]
            if key not in self.table[index]:
                self.table[index].append[key]
        
        elif self.collision_type == "Linear":
            while self.table[index] is not None:
                if self.table[index]==key:
                    return
                index=(index+1)%self.table_size
            self.table[index]=key
        
        else:
            if self.table[index] is None:
                self.table[index]=key
            else:
                id2=self.hash2(key,self.z2,self.c2)
                while self.table[index] is not None:
                    if self.table[index] == key:
                        return
                    index=(index+id2)%self.table_size
                self.table[index]=key
                    

        pass
    
    def find(self, key):
        index = self.hash(key, self.z, self.table_size)
        if self.collision_type == "Chain":
            if self.table[index] is not None and key in self.table[index]:
                return True
            return False
        
        elif self.collision_type == "Linear":
            tempindex=index
            while self.table[index] is not None:
                if self.table[index] == key:
                    return True
                index = (index+1)%self.table_size
                if index == tempindex:
                    return False
        else:
            index = self.hash(key, self.z, self.table_size)
            id2 = self.hash2(key, self.z2, self.c2)

            while self.table[index] is not None:
                if self.table[index] == key:
                    return True
                index = (index + id2) % self.table_size
                if index == id2:
                    return False
            return False
        pass
    
    def get_slot(self, key):
        index = self.hash(key, self.z, self.table_size)

        if self.collision_type == "Chain":
            if self.table[index] is not None and key in self.table[index]:
                return index
            return -1
        
        elif self.collision_type == "Linear":
            temp_index = index
            while self.table[index] is not None:
                if self.table[index] == key:
                    return index
                index= (index+temp_index)%self.table_size
                if index == temp_index:
                    return -1
        
        else:
            index = self.hash(key, self.z, self.table_size)
            id2 = self.hash2(key, self.z2, self.c2)

            while self.table[index] is not None:
                if self.table[index] == key:
                    return index
                index = (index + id2) % self.table_size
                if index == id2:
                    return -1
            return -1
        pass
    
    def get_load(self):
        super().get_load()
        pass
    
    def __str__(self):
        elements=[]
        for slot in self.table:
            if slot is None:
                elements.append("⟨EMPTY⟩")
            elif self.collision_type == "Chain":
                elements.append(" ; ".join(map(str,slot)))
            else:
                elements.append(str(slot))
        return " | ".join(elements)
    
class HashMap(HashTable):
    def __init__(self, collision_type, params):
        super().__init__(collision_type, params)
        pass
    
    def insert(self, x):
        # x = (key, value)
        key,value=x
        index=self.hash(key, self.z, self.table_size)

        if self.collision_type == "Chain":
            if self.table[index] is None:
                self.table[index]=[]
            self.table[index].append([key,value])#because unique books
        
        elif self.collision_type == "Linear":
            tempindex=index
            while self.table[index] is not None:
                index=(index+1)%self.table_size
                if index==tempindex:
                    return
            self.table[index]=[key,value]
        
        else:
            id2=self.hash2(key, self.z2, self.c2)
            while self.table[index] is not None:
                index=(index+id2)%self.table_size
            self.table[index]=[key,value]
        pass
    
    def find(self, key):
        index=self.hash(key, self.z, self.table_size)

        if self.collision_type == "Chain":
            if self.table[index] is not None:
                for [keyfound,value] in self.table[index]:
                    if keyfound == key:
                        return value
                return None
            return None
        
        elif self.collision_type == "Linear":
            tempindex=index
            while self.table[index] is not None:
                if self.table[index][0] == key:
                    return self.table[index][1]
                index=(index+1)%self.table_size
                if index == tempindex:
                    return None
            return None
    
        else:
            id2=self.hash2(key, self.z2, self.table_size)
            temp_index=index
            while self.table[index] is not None:
                if self.table[index][0] == key:
                    return self.table[index][1]
                index = (index+id2)%self.table_size
                if index==temp_index:
                    return None
            return None
        pass
    
    def get_slot(self, key):
        index = self.hash(key, self.z, self.table_size)

        if self.collision_type == "Chain":
            if self.table[index] is not None:
                for [keyfound,value] in self.table[index]:
                    if keyfound == key:
                        return index
                return None
            return None
        
        elif self.collision_type == "Linear":
            temp_index=index
            while self.table[index] is not None:
                if self.table[index][0] == key:
                    return index
                index=(index+1)%self.table_size
                if index == temp_index:
                    break
            return None
        
        else:
            id2=self.hash2(key,self.z2,self.c2)
            tempindex=index
            while self.table[index] is not None:
                if self.table[index][0] == key:
                    return index
                index= (index+id2)%self.table_size
                if index==tempindex:
                    break
            return None
        pass
    
    def get_load(self):
        super().get_load()
        pass
    
    def __str__(self):
        elements=[]
        for slot in self.table:
            if slot is None:
                elements.append("⟨EMPTY⟩")
            else:
                if self.collision_type == "Chain":
                    chain_elements = [f"({key}, {value})" for key, value in slot]
                    elements.append(" ; ".join(chain_elements))
                else:
                    key, value= slot
                    elements.append(f"({key},{value})")
        return " | ".join(elements)