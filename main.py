import tkinter as tk
from tkinter import ttk
from notes import NotesTab
from todos import TodoTab

root = tk.Tk()
root.title("Notes & To-Do App")
root.geometry("650x600")

style = ttk.Style()
style.theme_use("clam")
style.configure("TNotebook.Tab", font=("Arial", 12))
style.configure("TButton", font=("Arial", 10))

tab_control = ttk.Notebook(root)

# Notes Tab
notes_frame = ttk.Frame(tab_control)
notes_tab = NotesTab(notes_frame)
tab_control.add(notes_frame, text="Notes")

# To-Do Tab
todo_frame = ttk.Frame(tab_control)
todo_tab = TodoTab(todo_frame)
tab_control.add(todo_frame, text="To-Do List")

tab_control.pack(expand=1, fill="both")
root.mainloop()
