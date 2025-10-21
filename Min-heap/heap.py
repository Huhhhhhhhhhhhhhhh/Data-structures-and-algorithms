class Heap:
    def __init__(self, comparison_function, init_array=None):
        self.comparison_function = comparison_function
        self.heap = init_array if init_array else []
        self.build_heap()
    
    def build_heap(self):
        for i in range(len(self.heap) // 2 - 1, -1, -1):
            self.heapify_down(i)

    def heapify_down(self, idx):
        left = 2 * idx + 1
        right = 2 * idx + 2
        smallest = idx

        if left < len(self.heap) and self.comparison_function(self.heap[left], self.heap[smallest]):
            smallest = left
        if right < len(self.heap) and self.comparison_function(self.heap[right], self.heap[smallest]):
            smallest = right
        if smallest != idx:
            self.heap[smallest], self.heap[idx] = self.heap[idx], self.heap[smallest]
            self.heapify_down(smallest)

    def insert(self, value):
        self.heap.append(value)
        self.heapify_up(len(self.heap) - 1)
    
    def heapify_up(self, idx):
        parent = (idx - 1) // 2
        while idx > 0 and self.comparison_function(self.heap[idx], self.heap[parent]):
            self.heap[idx], self.heap[parent] = self.heap[parent], self.heap[idx]
            idx = parent
            parent = (idx - 1) // 2

    def extract(self):
        if len(self.heap) == 0:
            return None
        root = self.heap[0]
        last = self.heap.pop()
        if len(self.heap) > 0:
            self.heap[0] = last
            self.heapify_down(0)
        return root
    
    def top(self):
        if not self.heap:
            return None
        return self.heap[0]
    
    def is_empty(self):
        return len(self.heap) == 0 
    
    def __len__(self):
        return len(self.heap)
    
    def __getitem__(self, idx):
        return self.heap[idx]