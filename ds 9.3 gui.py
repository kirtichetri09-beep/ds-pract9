import tkinter as tk
from tkinter import messagebox, simpledialog
from collections import defaultdict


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
        for vertex in traversal:
            if vertex not in dfs_tree:
                dfs_tree[vertex] = []

        return dfs_tree, traversal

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
        messagebox.showerror(
            "Error",
            "vertex cannot be empty."
        )
        return

    if g.add_vertex(vertex):
        output.insert(
            tk.END,
            f"vertex {vertex} added successfully.\n"
        )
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

    vertex1 = vertex1.strip().upper()

#get second vertex
    vertex2 = simpledialog.askstring(
        "Add Edge",
        "Enter second vertex:"
    )

    if vertex2 is None:
        return

    vertex2 = vertex2.strip().upper()

    if vertex1 == "" or vertex2 == "":
        messagebox.showerror(
            "Error",
            "vertices cannot be empty."
        )
        return

    if g.add_edge(vertex1, vertex2):
        output.insert(
            tk.END,
            f"edge added: {vertex1} - {vertex2}\n"
        )
    else:
        messagebox.showerror(
            "Error",
            "both vertices must exist."
        )


def display_graph():
#display graph
    output.delete("1.0", tk.END)

    if not g.graph:
        output.insert(
            tk.END,
            "graph is empty.\n"
        )
        return

    output.insert(
        tk.END,
        "GRAPH\n"
    )

    output.insert(
        tk.END,
        "-----------------------------\n"
    )

    output.insert(
        tk.END,
        g.display()
    )


def dfs_traversal():
#check if graph is empty
    if not g.graph:
        messagebox.showwarning(
            "Warning",
            "graph is empty."
        )
        return

#get starting vertex
    start = simpledialog.askstring(
        "DFS Traversal",
        "Enter starting vertex:"
    )

    if start is None:
        return

    start = start.strip().upper()

    dfs_tree, traversal = g.dfs_tree(start)

    if not traversal:
        messagebox.showerror(
            "Error",
            "starting vertex does not exist."
        )
        return

    output.delete(
        "1.0",
        tk.END
    )

    output.insert(
        tk.END,
        "DEPTH-FIRST SEARCH\n"
    )

    output.insert(
        tk.END,
        "-----------------------------\n"
    )

    output.insert(
        tk.END,
        "Traversal: " + " -> ".join(traversal) + "\n"
    )


def show_dfs_tree():
#check if graph is empty
    if not g.graph:
        messagebox.showwarning(
            "Warning",
            "graph is empty."
        )
        return

#get starting vertex
    start = simpledialog.askstring(
        "DFS Tree",
        "Enter starting vertex:"
    )

    if start is None:
        return

    start = start.strip().upper()

    dfs_tree, traversal = g.dfs_tree(start)

    if not traversal:
        messagebox.showerror(
            "Error",
            "starting vertex does not exist."
        )
        return

    output.delete(
        "1.0",
        tk.END
    )

    output.insert(
        tk.END,
        f"DEPTH-FIRST TREE STARTING FROM {start}\n"
    )

    output.insert(
        tk.END,
        "-----------------------------\n"
    )

    for vertex, children in dfs_tree.items():
        output.insert(
            tk.END,
            f"{vertex}: {children}\n"
        )


def clear_output():
#clear output area
    output.delete(
        "1.0",
        tk.END
    )


def exit_program():
#close program
    root.destroy()


#main window
root = tk.Tk()

root.title("DEPTH FIRST TREE")
root.geometry("520x620")
root.resizable(False, False)
root.configure(bg="white")


#title
title = tk.Label(
    root,
    text="DEPTH FIRST TREE",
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
    "width": 14,
    "height": 2,
    "relief": "raised",
    "bd": 2
}


#add vertex button
tk.Button(
    button_frame,
    text="Add Vertex",
    command=add_vertex,
    **button_style
).grid(
    row=0,
    column=0,
    padx=8,
    pady=6
)


#add edge button
tk.Button(
    button_frame,
    text="Add Edge",
    command=add_edge,
    **button_style
).grid(
    row=0,
    column=1,
    padx=8,
    pady=6
)


#display graph button
tk.Button(
    button_frame,
    text="Display Graph",
    command=display_graph,
    **button_style
).grid(
    row=1,
    column=0,
    padx=8,
    pady=6
)


#dfs traversal button
tk.Button(
    button_frame,
    text="DFS Traversal",
    command=dfs_traversal,
    **button_style
).grid(
    row=1,
    column=1,
    padx=8,
    pady=6
)


#dfs tree button
tk.Button(
    button_frame,
    text="DFS Tree",
    command=show_dfs_tree,
    **button_style
).grid(
    row=2,
    column=0,
    padx=8,
    pady=6
)


#clear button
tk.Button(
    button_frame,
    text="Clear",
    command=clear_output,
    **button_style
).grid(
    row=2,
    column=1,
    padx=8,
    pady=6
)


#exit button
tk.Button(
    button_frame,
    text="Exit",
    command=exit_program,
    **button_style
).grid(
    row=3,
    column=0,
    columnspan=2,
    padx=8,
    pady=6
)


#output label
output_label = tk.Label(
    root,
    text="Output",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#173f5f"
)

output_label.pack(
    pady=(15, 5)
)


#output area
output = tk.Text(
    root,
    width=55,
    height=14,
    font=("Courier New", 10),
    bg="white",
    fg="black",
    relief="solid",
    bd=1
)

output.pack(
    padx=20,
    pady=5
)


root.mainloop()
