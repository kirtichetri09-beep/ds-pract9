from collections import defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
#add vertex if it does not exist
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2):
#add edge if both vertices exist
        if vertex1 in self.graph and vertex2 in self.graph:

#avoid duplicate edges
            if vertex2 not in self.graph[vertex1]:
                self.graph[vertex1].append(vertex2)

            if vertex1 not in self.graph[vertex2]:
                self.graph[vertex2].append(vertex1)

            return True

        return False

    def dfs_tree(self, start):
#check if starting vertex exists
        if start not in self.graph:
            return {}, []

        visited = set()
        dfs_tree = defaultdict(list)
        traversal = []

        def dfs(vertex):
#mark vertex as visited
            visited.add(vertex)
            traversal.append(vertex)

#visit adjacent vertices
            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    dfs_tree[vertex].append(neighbor)
                    dfs(neighbor)

#start dfs
        dfs(start)

#add vertices with no children
        for vertex in visited:
            if vertex not in dfs_tree:
                dfs_tree[vertex] = []

        return dfs_tree, traversal

    def display(self):
#display graph
        for vertex, edges in self.graph.items():
            print(f"{vertex}: {edges}")


if __name__ == "__main__":

    g = Graph()

    print("DEPTH FIRST TREE USING GRAPH")
    print("-----------------------------")

#get number of vertices
    n = int(input("Enter number of vertices: "))

#add vertices
    print("\nEnter vertices:")
    for i in range(n):
        vertex = input(f"Vertex {i + 1}: ").strip().upper()
        g.add_vertex(vertex)

#get number of edges
    e = int(input("\nEnter number of edges: "))

#add edges
    print("\nEnter edges:")

    for i in range(e):
        print(f"\nEdge {i + 1}")

        vertex1 = input("Enter first vertex: ").strip().upper()
        vertex2 = input("Enter second vertex: ").strip().upper()

        if g.add_edge(vertex1, vertex2):
            print(f"edge added: {vertex1} - {vertex2}")
        else:
            print("invalid edge: both vertices must exist.")

#display graph
    print("\nGraph:")
    g.display()

#get starting vertex
    start_vertex = input(
        "\nEnter starting vertex for DFS: "
    ).strip().upper()

#perform dfs
    dfs_tree, traversal = g.dfs_tree(start_vertex)

    if not traversal:
        print("starting vertex does not exist.")
    else:
#display dfs traversal
        print("\nDepth-First Search:")
        print(" -> ".join(traversal))

#display dfs tree
        print(
            f"\nDepth-First Tree starting from {start_vertex}:"
        )

        for vertex, children in dfs_tree.items():
            print(f"{vertex}: {children}")
