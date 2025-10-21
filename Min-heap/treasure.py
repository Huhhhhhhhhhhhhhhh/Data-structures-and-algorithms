class Treasure:
    def __init__(self, id, size, arrival_time):
        self.id = id
        self.size = size
        self.arrival_time = arrival_time
        self.completion_time = None
        self.remaining_size=size

    def calculate_priority(self, current_time):
        wait_time = current_time - self.arrival_time
        return wait_time - self.remaining_size