import tkinter as tk # Folder: tkToDo | File: todo.py
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To‑Do List Manager")
        self.root.geometry("400x360")

        # Entry for new items
        self.entry = tk.Entry(self.root, width=30)
        self.entry.pack(pady=10)

        # Add button
        self.add_btn = tk.Button(self.root, text="Add", width=10, command=self.add_item)
        self.add_btn.pack(pady=5)

        # Listbox to display items
        self.listbox = tk.Listbox(self.root, width=45, height=10)
        self.listbox.pack(pady=10)
        self.listbox.bind('<Double-Button-1>', self.on_select)

        # Delete button
        self.delete_btn = tk.Button(self.root, text="Delete", width=10, command=self.delete_item)
        self.delete_btn.pack(pady=5)

    def add_item(self):
        item = self.entry.get().strip()
        if item:
            self.listbox.insert(tk.END, item)
            self.entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a task.")

    def delete_item(self):
        selected_indices = self.listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Warning", "Please select a task to delete.")
            return
        for index in reversed(selected_indices):  # delete from end to keep indices valid
            self.listbox.delete(index)

    def on_select(self, event):
        # Optional: show selected item on double-click
        selection = self.listbox.get(self.listbox.curselection())
        messagebox.showinfo("Selected", f"You selected: {selection}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
