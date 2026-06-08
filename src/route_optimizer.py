import pandas as pd
import heapq


class RouteOptimizer:

    def __init__(self):
        self.graph = {}

    def load_from_csv(self, file_path):

        df = pd.read_csv(file_path)

        for _, row in df.iterrows():

            source = row["source"]
            destination = row["destination"]
            distance = row["distance"]

            if source not in self.graph:
                self.graph[source] = []

            self.graph[source].append(
                (destination, distance)
            )

            if destination not in self.graph:
                self.graph[destination] = []

    def dijkstra(self, start):

        distances = {
            node: float("inf")
            for node in self.graph
        }

        distances[start] = 0

        pq = [(0, start)]

        previous = {}

        while pq:

            current_distance, current_node = heapq.heappop(pq)

            if current_distance > distances[current_node]:
                continue

            for neighbor, weight in self.graph[current_node]:

                distance = current_distance + weight

                if distance < distances[neighbor]:

                    distances[neighbor] = distance

                    previous[neighbor] = current_node

                    heapq.heappush(
                        pq,
                        (distance, neighbor)
                    )

        return distances, previous

    def get_shortest_path(self, start, destination):

        distances, previous = self.dijkstra(start)

        if destination not in distances:
            return None, None

        if distances[destination] == float("inf"):
            return None, None

        path = []

        current = destination

        while current != start:

            path.append(current)

            current = previous[current]

        path.append(start)

        path.reverse()

        return path, distances[destination]