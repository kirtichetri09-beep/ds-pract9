import tkinter as tk
from tkinter import messagebox


def linear_probing_insert(hash_size, data):
    hash_table = [None] * hash_size
    messages = []

    for value in data:
        hash_index = value % hash_size
        start_index = hash_index

#find an empty position
        while hash_table[hash_index] is not None:
            hash_index = (hash_index + 1) % hash_size

#check if the table is full
            if hash_index == start_index:
                messages.append(
                    f"cannot insert {value}: hash table is full!"
                )
                return hash_table, messages

        hash_table[hash_index] = value
        messages.append(
            f"inserted {value} at index {hash_index}"
        )

    return hash_table, messages


def insert_values():
#get hash table size
    try:
        hash_size = int(size_entry.get())

        if hash_size <= 0:
            messagebox.showerror(
                "Error",
                "hash table size must be greater than 0."
            )
            return

    except ValueError:
        messagebox.showerror(
            "Error",
            "please enter a valid integer for hash table size."
        )
        return

#get data
    data_input = data_entry.get().strip()

    if not data_input:
        messagebox.showerror(
            "Error",
            "please enter data."
        )
        return

    try:
        data = list(map(int, data_input.split()))
    except ValueError:
        messagebox.showerror(
            "Error",
            "please enter only integer values."
        )
        return

#perform linear probing
    final_table, messages = linear_probing_insert(
        hash_size,
        data
    )

#clear output
    output.delete("1.0", tk.END)

#display insertion details
    output.insert(
        tk.END,
        "LINEAR PROBING\n"
    )

    output.insert(
        tk.END,
        "-----------------------------\n"
    )

    for message in messages:
        output.insert(
            tk.END,
            message + "\n"
        )

#display final table
    output.insert(
        tk.END,
        "\nFINAL HASH TABLE:\n"
    )

    output.insert(
        tk.END,
        "-----------------------------\n"
    )

    for index, value in enumerate(final_table):
        output.insert(
            tk.END,
            f"Index {index}: {value}\n"
        )


def clear_output():
#clear input fields and output
    size_entry.delete(0, tk.END)
    data_entry.delete(0, tk.END)
    output.delete("1.0", tk.END)


def exit_program():
#close program
    root.destroy()


#main window
root = tk.Tk()

root.title("LINEAR PROBING")
root.geometry("550x600")
root.resizable(False, False)
root.configure(bg="white")


#title
title = tk.Label(
    root,
    text="LINEAR PROBING",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#173f5f"
)

title.pack(pady=20)


#input frame
input_frame = tk.Frame(
    root,
    bg="white"
)

input_frame.pack(pady=5)


#hash table size label
size_label = tk.Label(
    input_frame,
    text="Hash Table Size:",
    font=("Arial", 11, "bold"),
    bg="white",
    fg="#173f5f"
)

size_label.grid(
    row=0,
    column=0,
    padx=10,
    pady=10
)


#hash table size entry
size_entry = tk.Entry(
    input_frame,
    width=25,
    font=("Arial", 11)
)

size_entry.grid(
    row=0,
    column=1,
    padx=10,
    pady=10
)


#data label
data_label = tk.Label(
    input_frame,
    text="Enter Data:",
    font=("Arial", 11, "bold"),
    bg="white",
    fg="#173f5f"
)

data_label.grid(
    row=1,
    column=0,
    padx=10,
    pady=10
)


#data entry
data_entry = tk.Entry(
    input_frame,
    width=25,
    font=("Arial", 11)
)

data_entry.grid(
    row=1,
    column=1,
    padx=10,
    pady=10
)


#button frame
button_frame = tk.Frame(
    root,
    bg="white"
)

button_frame.pack(pady=10)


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


#insert button
tk.Button(
    button_frame,
    text="Insert",
    command=insert_values,
    **button_style
).grid(
    row=0,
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
    row=0,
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
    row=1,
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
    width=58,
    height=18,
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
