from collections import deque, defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
#add vertex if it does not exist
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2):
#add edge only if both vertices exist
        if vertex1 in self.graph and vertex2 in self.graph:
            self.graph[vertex1].append(vertex2)
            self.graph[vertex2].append(vertex1)

    def bfs_tree(self, start):
#check if starting vertex exists
        if start not in self.graph:
            print("starting vertex does not exist.")
            return {}

        visited = set()
        bfs_tree = defaultdict(list)
        queue = deque([start])

#mark starting vertex as visited
        visited.add(start)

        while queue:
            current = queue.popleft()

#visit all adjacent vertices
            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    bfs_tree[current].append(neighbor)
                    queue.append(neighbor)

#add vertices with no children
        for vertex in visited:
            if vertex not in bfs_tree:
                bfs_tree[vertex] = []

        return bfs_tree

    def display(self):
#display the graph
        for vertex, edges in self.graph.items():
            print(f"{vertex}: {edges}")


def print_bfs_tree(bfs_tree, start):
#display the breadth-first tree
    print(f"\nBreadth-First Tree starting from {start}:")
    for vertex, children in bfs_tree.items():
        print(f"{vertex}: {children}")


if __name__ == "__main__":
    g = Graph()

#add vertices
    for vertex in ['A', 'B', 'C', 'D', 'E', 'F']:
        g.add_vertex(vertex)

#add edges
    g.add_edge('A', 'B')
    g.add_edge('A', 'C')
    g.add_edge('B', 'D')
    g.add_edge('B', 'E')
    g.add_edge('C', 'F')

    print("Graph:")
    g.display()

#perform bfs from vertex A
    start_vertex = 'A'
    bfs_tree = g.bfs_tree(start_vertex)

    print_bfs_tree(bfs_tree, start_vertex)
