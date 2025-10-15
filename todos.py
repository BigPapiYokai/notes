import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from storage import load_todos, save_todos

class TodoTab:
    def __init__(self, master):
        self.master = master
        self.todos = load_todos()
        self.checkbox_vars = []

        top_frame = ttk.Frame(master)
        top_frame.pack(pady=5, fill="x")

        ttk.Label(top_frame, text="Category:").pack(side="left", padx=2)
        self.category_entry = ttk.Entry(top_frame)
        self.category_entry.pack(side="left", padx=2, fill="x", expand=True)

        ttk.Label(top_frame, text="Task:").pack(side="left", padx=2)
        self.task_entry = ttk.Entry(top_frame, width=30)
        self.task_entry.pack(side="left", padx=2)

        ttk.Button(top_frame, text="Add Task", command=self.add_task).pack(side="left", padx=2)
        ttk.Button(top_frame, text="Delete Completed", command=self.delete_task).pack(side="left", padx=2)

        # Scrollable tasks frame
        self.canvas = tk.Canvas(master)
        self.scrollbar = ttk.Scrollbar(master, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.refresh_tasks()

    def add_task(self):
        task = self.task_entry.get().strip()
        category = self.category_entry.get().strip() or "General"
        if not task:
            messagebox.showwarning("Warning", "Task cannot be empty!")
            return

        if category not in self.todos:
            self.todos[category] = []

        self.todos[category].append({"task": task, "done": False})
        save_todos(self.todos)
        self.task_entry.delete(0, tk.END)
        self.refresh_tasks()

    def delete_task(self):
        to_delete = []
        for idx, (cat, i, var) in enumerate(self.checkbox_vars):
            if var.get() == 1:  # checked
                to_delete.append((cat, i))

        for cat, i in reversed(to_delete):
            del self.todos[cat][i]
            if not self.todos[cat]:
                del self.todos[cat]

        save_todos(self.todos)
        self.refresh_tasks()

    def edit_task(self, category, idx):
        old_task = self.todos[category][idx]["task"]
        new_task = simpledialog.askstring("Edit Task", "Edit your task:", initialvalue=old_task)
        if new_task is not None and new_task.strip():
            self.todos[category][idx]["task"] = new_task.strip()
            save_todos(self.todos)
            self.refresh_tasks()

    def toggle_done(self, category, idx, var):
        self.todos[category][idx]["done"] = bool(var.get())
        save_todos(self.todos)

    def refresh_tasks(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        self.checkbox_vars = []

        for cat, tasks_list in self.todos.items():
            ttk.Label(self.scrollable_frame, text=f"{cat}:", font=("Arial", 10, "bold")).pack(anchor="w", pady=(5,0))
            for i, task in enumerate(tasks_list):
                var = tk.IntVar(value=task["done"])
                cb = tk.Checkbutton(self.scrollable_frame, text=task["task"], variable=var,
                                    command=lambda c=cat, idx=i, v=var: self.toggle_done(c, idx, v))
                cb.pack(anchor="w", padx=20)
                cb.bind("<Double-Button-1>", lambda e, c=cat, idx=i: self.edit_task(c, idx))
                self.checkbox_vars.append((cat, i, var))
