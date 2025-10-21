from heap import Heap
class CrewMate:
    def __init__(self, id):
        self.treasures = Heap(lambda x, y: x[1] > y[1] or (x[1] == y[1] and x[0].id < y[0].id))
        self.load = 0
        self.id = id
        self.total_completion_time=0
        self.completion_time=0

    def add_treasure(self, treasure,current_time):
        priority_score = treasure.calculate_priority(current_time)
        self.treasures.insert((treasure, priority_score))

    def process_treasure(self, current_time,t2):
        if not self.treasures.is_empty():
            treasure, _ = self.treasures.extract()
            self.load += treasure.size
            if t2 is not None:
                if treasure.size>t2.arrival_time:
                  treasure.remaining_time = treasure.size - t2.arrival_time + 2
                  current_time = current_time+t2.arrival_time-2
                  priority_score2 = treasure.calculate_priority(current_time)
                  self.treasures.insert((treasure,priority_score2))
                else:
                  treasure.remaining_time=0
                  treasure.completion_time=current_time+treasure.size
                  self.total_completion_time=current_time+treasure.size
                  current_time=current_time+t2.arrival_time-1
                  priority_score2 = treasure.calculate_priority(current_time)
                  self.treasures.insert((treasure,priority_score2))
            else:
                treasure.completion_time = current_time + treasure.size
                self.total_completion_time=current_time+treasure.size
                priority_score2 = treasure.calculate_priority(current_time)
                self.treasures.insert((treasure,priority_score2))
            return None