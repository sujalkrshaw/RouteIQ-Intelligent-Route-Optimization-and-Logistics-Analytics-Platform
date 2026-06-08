from collections import defaultdict, deque

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v, weight):
        self.graph[u].append((v, weight))

    def display(self):
        print("\nGraph Structure:")
        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")

    # BFS Traversal
    def bfs(self, start):
        visited = set()
        queue = deque([start])

        print("\nBFS Traversal:")

        while queue:
            node = queue.popleft()

            if node not in visited:
                print(node, end=" ")
                visited.add(node)

                for neighbor, _ in self.graph[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)

    # DFS Traversal
    def dfs(self, start):
        visited = set()

        print("\n\nDFS Traversal:")

        def dfs_recursive(node):
            visited.add(node)
            print(node, end=" ")

            for neighbor, _ in self.graph[node]:
                if neighbor not in visited:
                    dfs_recursive(neighbor)

        dfs_recursive(start)


if __name__ == "__main__":

    g = Graph()

    g.add_edge("A", "B", 5)
    g.add_edge("A", "C", 8)
    g.add_edge("B", "D", 6)
    g.add_edge("C", "D", 4)
    g.add_edge("D", "E", 7)

    g.display()

    g.bfs("A")

    g.dfs("A")