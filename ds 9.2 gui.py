import tkinter as tk
from tkinter import messagebox, simpledialog
from collections import deque, defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
#add vertex if it does not exist
        if vertex not in self.graph:
            self.graph[vertex] = []
            return True
        return False

    def add_edge(self, vertex1, vertex2):
#add edge if both vertices exist
        if vertex1 in self.graph and vertex2 in self.graph:
            if vertex2 not in self.graph[vertex1]:
                self.graph[vertex1].append(vertex2)

            if vertex1 not in self.graph[vertex2]:
                self.graph[vertex2].append(vertex1)

            return True

        return False

    def bfs_tree(self, start):
#check if starting vertex exists
        if start not in self.graph:
            return None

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

    def bfs_traversal(self, start):
#check if starting vertex exists
        if start not in self.graph:
            return None

        visited = set()
        traversal = []
        queue = deque([start])

#mark starting vertex as visited
        visited.add(start)

        while queue:
            current = queue.popleft()
            traversal.append(current)

#visit adjacent vertices
            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal

    def display(self):
#display graph
        result = ""

        for vertex, edges in self.graph.items():
            result += f"{vertex}: {edges}\n"

        return result


#global graph object
g = Graph()


def add_vertex():
#get vertex from user
    vertex = simpledialog.askstring(
        "Add Vertex",
        "Enter vertex:"
    )

    if vertex is None:
        return

    vertex = vertex.strip().upper()

    if vertex == "":
        messagebox.showerror("Error", "Vertex cannot be empty.")
        return

    if g.add_vertex(vertex):
        output.insert(tk.END, f"vertex {vertex} added successfully.\n")
    else:
        messagebox.showwarning(
            "Warning",
            f"vertex {vertex} already exists."
        )


def add_edge():
#get first vertex
    vertex1 = simpledialog.askstring(
        "Add Edge",
        "Enter first vertex:"
    )

    if vertex1 is None:
        return

#get second vertex
    vertex2 = simpledialog.askstring(
        "Add Edge",
        "Enter second vertex:"
    )

    if vertex2 is None:
        return

    vertex1 = vertex1.strip().upper()
    vertex2 = vertex2.strip().upper()

    if vertex1 == "" or vertex2 == "":
        messagebox.showerror("Error", "Vertices cannot be empty.")
        return

    if g.add_edge(vertex1, vertex2):
        output.insert(
            tk.END,
            f"edge added between {vertex1} and {vertex2}.\n"
        )
    else:
        messagebox.showerror(
            "Error",
            "both vertices must exist before adding an edge."
        )


def display_graph():
#display current graph
    output.delete("1.0", tk.END)

    if not g.graph:
        output.insert(tk.END, "graph is empty.\n")
        return

    output.insert(tk.END, "GRAPH\n")
    output.insert(tk.END, "--------------------\n")
    output.insert(tk.END, g.display())


def bfs_traversal():
#get starting vertex
    if not g.graph:
        messagebox.showwarning("Warning", "Graph is empty.")
        return

    start = simpledialog.askstring(
        "BFS Traversal",
        "Enter starting vertex:"
    )

    if start is None:
        return

    start = start.strip().upper()

    traversal = g.bfs_traversal(start)

    if traversal is None:
        messagebox.showerror(
            "Error",
            f"vertex {start} does not exist."
        )
        return

    output.delete("1.0", tk.END)
    output.insert(tk.END, "BREADTH-FIRST SEARCH\n")
    output.insert(tk.END, "--------------------\n")
    output.insert(
        tk.END,
        "Traversal: " + " -> ".join(traversal) + "\n"
    )


def show_bfs_tree():
#get starting vertex
    if not g.graph:
        messagebox.showwarning("Warning", "Graph is empty.")
        return

    start = simpledialog.askstring(
        "BFS Tree",
        "Enter starting vertex:"
    )

    if start is None:
        return

    start = start.strip().upper()

    tree = g.bfs_tree(start)

    if tree is None:
        messagebox.showerror(
            "Error",
            f"vertex {start} does not exist."
        )
        return

    output.delete("1.0", tk.END)

    output.insert(
        tk.END,
        f"BREADTH-FIRST TREE STARTING FROM {start}\n"
    )
    output.insert(tk.END, "--------------------\n")

    for vertex, children in tree.items():
        output.insert(
            tk.END,
            f"{vertex}: {children}\n"
        )


def clear_output():
#clear output area
    output.delete("1.0", tk.END)


def exit_program():
#close application
    root.destroy()


#main window
root = tk.Tk()
root.title("BREADTH FIRST SEARCH")
root.geometry("500x600")
root.resizable(False, False)
root.configure(bg="white")


#title
title = tk.Label(
    root,
    text="BREADTH FIRST SEARCH",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#173f5f"
)
title.pack(pady=20)


#button frame
button_frame = tk.Frame(
    root,
    bg="white"
)
button_frame.pack()


#button style
button_style = {
    "font": ("Arial", 10, "bold"),
    "bg": "#174a70",
    "fg": "white",
    "activebackground": "#0f3550",
    "activeforeground": "white",
    "width": 13,
    "height": 2,
    "relief": "raised",
    "bd": 2
}


#buttons
btn_add_vertex = tk.Button(
    button_frame,
    text="Add Vertex",
    command=add_vertex,
    **button_style
)
btn_add_vertex.grid(row=0, column=0, padx=8, pady=6)


btn_add_edge = tk.Button(
    button_frame,
    text="Add Edge",
    command=add_edge,
    **button_style
)
btn_add_edge.grid(row=0, column=1, padx=8, pady=6)


btn_display = tk.Button(
    button_frame,
    text="Display Graph",
    command=display_graph,
    **button_style
)
btn_display.grid(row=1, column=0, padx=8, pady=6)


btn_bfs = tk.Button(
    button_frame,
    text="BFS Traversal",
    command=bfs_traversal,
    **button_style
)
btn_bfs.grid(row=1, column=1, padx=8, pady=6)


btn_tree = tk.Button(
    button_frame,
    text="BFS Tree",
    command=show_bfs_tree,
    **button_style
)
btn_tree.grid(row=2, column=0, padx=8, pady=6)


btn_clear = tk.Button(
    button_frame,
    text="Clear",
    command=clear_output,
    **button_style
)
btn_clear.grid(row=2, column=1, padx=8, pady=6)


btn_exit = tk.Button(
    button_frame,
    text="Exit",
    command=exit_program,
    **button_style
)
btn_exit.grid(row=3, column=0, columnspan=2, padx=8, pady=6)


#output label
output_label = tk.Label(
    root,
    text="Output",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#173f5f"
)
output_label.pack(pady=(15, 5))


#output area
output = tk.Text(
    root,
    width=50,
    height=13,
    font=("Courier New", 10),
    bg="white",
    fg="black",
    relief="solid",
    bd=1
)
output.pack(padx=20, pady=5)


root.mainloop()
