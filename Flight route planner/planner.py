from flight import Flight


class Planner:
    def __init__(self, flights):
        # Determine the maximum city number to size the adjacency list
        max_city = max(max(flight.start_city, flight.end_city) for flight in flights) + 1
        self.adjacency_list = [[] for _ in range(max_city)]  # List of lists to hold flights for each city
        
        self.build_graph(flights)

    def build_graph(self, flights):
        """Builds the graph's adjacency list from a list of flights in O(m) time."""
        for flight in flights:
            self.adjacency_list[flight.start_city].append(flight)

    def least_flights_ealiest_route(self, start_city, end_city, t1, t2):
        """
        Finds the route with the least number of flights from start_city to end_city,
        departing after t1 and arriving before t2. If multiple routes have the same
        number of flights, the one that arrives the earliest is chosen.

        Args:
            start_city (int): The city from which to start the journey.
            end_city (int): The destination city.
            t1 (int): The earliest departure time.
            t2 (int): The latest arrival time.

        Returns:
            List[Flight]: The list of flights representing the chosen route, or an empty list if no valid route exists.
        """
        # Queue to store (num_flights, arrival_time, current_city, route)
        queue = [(0, 0, start_city, [])]  # Format: (num_flights, arrival_time, current_city, path)
        visited = [float('inf')] * len(self.adjacency_list)  # To track minimum flights to each city
        
        while queue:
            # Manually find the minimum item since we can't use a priority queue
            min_index = 0
            for i in range(1, len(queue)):
                if (queue[i][0] < queue[min_index][0]) or (queue[i][0] == queue[min_index][0] and queue[i][1] < queue[min_index][1]):
                    min_index = i
            
            num_flights, current_time, city, route = queue.pop(min_index)

            if city == end_city and current_time <= t2:
                return route  # Found the optimal route

            if visited[city] <= num_flights:
                continue

            visited[city] = num_flights

            for flight in self.adjacency_list[city]:
                # Check time constraints for departure, arrival, and layover
                if (flight.departure_time >= current_time and flight.departure_time >= t1 and flight.arrival_time <= t2 and 
                    (not route or flight.departure_time >= route[-1].arrival_time + 20)
                ):
                    route.append(flight)
                    queue.append((num_flights + 1, flight.arrival_time, flight.end_city, route))

        return []  # No valid route found
    
    def cheapest_route(self, start_city, end_city, t1, t2):
        """
        Return List[Flight]: A route from start_city to end_city, which departs after t1 (>= t1) and
        arrives before t2 (<=) satisfying: 
        The route is a cheapest route
        """
        queue = [(0, 0, start_city, [])]  # Format: (total_fare, current_time, current_city, path)
        visited = [float('inf')] * len(self.adjacency_list)  # To track minimum fare to each city
        
        while queue:
            # Manually find the minimum fare path since we can't use a priority queue
            min_index = 0
            for i in range(1, len(queue)):
                if queue[i][0] < queue[min_index][0]:
                    min_index = i
            
            total_fare, current_time, city, route = queue.pop(min_index)

            if city == end_city and current_time <= t2:
                return route  # Found the cheapest route

            if visited[city] <= total_fare:
                continue

            visited[city] = total_fare

            for flight in self.adjacency_list[city]:
                # Check time constraints for departure, arrival, and layover
                if (
                    flight.departure_time >= current_time and
                    flight.departure_time >= t1 and
                    flight.arrival_time <= t2 and
                    (not route or flight.departure_time >= route[-1].arrival_time + 20)
                ):
                    route.append(flight)
                    queue.append((total_fare + flight.fare, flight.arrival_time, flight.end_city, route))

        return []  # No valid route found
    
    def least_flights_cheapest_route(self, start_city, end_city, t1, t2):
        """
        Return List[Flight]: A route from start_city to end_city, which departs after t1 (>= t1) and
        arrives before t2 (<=) satisfying: 
        The route has the least number of flights, and within routes with same number of flights, 
        is the cheapest
        """
        queue = [(0, 0, 0, start_city, [])]  # Format: (num_flights, total_fare, current_time, current_city, path)
        visited = [[float('inf'), float('inf')] for _ in range(len(self.adjacency_list))]
        # visited[city] stores (min_flights, min_fare) to reach that city
        
        while queue:
            # Manually find the minimum entry by (num_flights, total_fare) priority
            min_index = 0
            for i in range(1, len(queue)):
                if (queue[i][0], queue[i][1]) < (queue[min_index][0], queue[min_index][1]):
                    min_index = i
            
            num_flights, total_fare, current_time, city, route = queue.pop(min_index)
            
            # If reached end_city within t2, return the route
            if city == end_city and current_time <= t2:
                return route
            
            # Check if this path is better for visiting this city
            if visited[city][0] < num_flights or (visited[city][0] == num_flights and visited[city][1] <= total_fare):
                continue
            
            # Update the minimum flights and fare to reach this city
            visited[city] = [num_flights, total_fare]
            
            # Explore the neighbors (flights) of the current city
            for flight in self.adjacency_list[city]:
                # Check time constraints for departure, arrival, and layover
                if (
                    flight.departure_time >= current_time and
                    flight.departure_time >= t1 and
                    flight.arrival_time <= t2 and
                    (not route or flight.departure_time >= route[-1].arrival_time + 20)
                ):
                    route.append(flight)
                    queue.append((num_flights + 1, total_fare + flight.fare, flight.arrival_time, flight.end_city, route))
        
        return []