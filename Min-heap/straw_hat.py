from crewmate import CrewMate
from heap import Heap
from treasure import Treasure

class StrawHatTreasury:
    def __init__(self, m):
        self.crewmates = [CrewMate(_) for _ in range(m)]
        self.treasure_heap = Heap(lambda x, y: x.arrival_time < y.arrival_time)
        self.treasure_heap2=Heap(lambda x, y: x.arrival_time < y.arrival_time)
        self.current_time = 0

    def add_treasure(self, treasure):
        self.treasure_heap.insert(treasure)

    def mincrewmate(self):
        least_loaded_crewmate = min(self.crewmates, key=lambda cm: cm.load)
        return least_loaded_crewmate

    def get_completion_time(self):
        value=0
        for i in range(len(self.treasure_heap)):
            self.treasure_heap2.insert(self.treasure_heap[i])
        while not self.treasure_heap2.is_empty():
            treasure = self.treasure_heap2.extract()
            if not self.treasure_heap2.is_empty():
                treasure2=self.treasure_heap2.top()
            else:
                treasure2=None
            if treasure.arrival_time > self.current_time:
                self.current_time = treasure.arrival_time
            least_loaded_crewmate = self.mincrewmate()
            least_loaded_crewmate.add_treasure(treasure,self.current_time)
            value+=1
            if treasure2!=None:
                least_loaded_crewmate.process_treasure(self.current_time,treasure2)
            else:
                least_loaded_crewmate.process_treasure(self.current_time,None)
        treasure_list = []
        for crewmate in self.crewmates:
            for treasure_tuple in crewmate.treasures.heap:
                treasure = treasure_tuple[0]
                treasure_list.append(treasure)

        treasure_list.sort(key=lambda x: x.id)
        for crewmate in self.crewmates:
            crewmate.treasures = Heap(lambda x, y: x[1] > y[1] or (x[1] == y[1] and x[0].id < y[0].id))

        return treasure_list