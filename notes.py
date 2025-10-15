import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from storage import load_notes, save_notes

class NotesTab:
    def __init__(self, master):
        self.master = master
        self.notes = load_notes()

        top_frame = ttk.Frame(master)
        top_frame.pack(pady=5, fill="x")

        ttk.Label(top_frame, text="Category:").pack(side="left", padx=2)
        self.category_entry = ttk.Entry(top_frame)
        self.category_entry.pack(side="left", padx=2, fill="x", expand=True)

        ttk.Label(top_frame, text="Note:").pack(side="left", padx=2)
        self.note_entry = ttk.Entry(top_frame, width=30)
        self.note_entry.pack(side="left", padx=2)

        ttk.Button(top_frame, text="Add Note", command=self.add_note).pack(side="left", padx=2)
        ttk.Button(top_frame, text="Delete Selected", command=self.delete_note).pack(side="left", padx=2)

        # Scrollable listbox
        self.list_frame = ttk.Frame(master)
        self.list_frame.pack(fill="both", expand=True, pady=5)

        self.scrollbar = ttk.Scrollbar(self.list_frame)
        self.scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(self.list_frame, yscrollcommand=self.scrollbar.set, font=("Arial", 11))
        self.listbox.pack(side="left", fill="both", expand=True)
        self.scrollbar.config(command=self.listbox.yview)

        self.listbox.bind("<Double-Button-1>", self.edit_note)

        self.refresh_listbox()

    def add_note(self):
        note = self.note_entry.get().strip()
        category = self.category_entry.get().strip() or "General"
        if not note:
            messagebox.showwarning("Warning", "Note cannot be empty!")
            return

        if category not in self.notes:
            self.notes[category] = []

        self.notes[category].append(note)
        save_notes(self.notes)
        self.note_entry.delete(0, tk.END)
        self.refresh_listbox()

    def delete_note(self):
        selection = self.listbox.curselection()
        if not selection:
            return
        idx = selection[0]
        category, note_idx = self.list_items[idx]
        del self.notes[category][note_idx]
        if not self.notes[category]:
            del self.notes[category]
        save_notes(self.notes)
        self.refresh_listbox()

    def edit_note(self, event):
        selection = self.listbox.curselection()
        if not selection:
            return
        idx = selection[0]
        category, note_idx = self.list_items[idx]
        old_note = self.notes[category][note_idx]
        new_note = simpledialog.askstring("Edit Note", "Edit your note:", initialvalue=old_note)
        if new_note is not None and new_note.strip():
            self.notes[category][note_idx] = new_note.strip()
            save_notes(self.notes)
            self.refresh_listbox()

    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        self.list_items = []
        for cat, notes_list in self.notes.items():
            for i, note in enumerate(notes_list):
                self.listbox.insert(tk.END, f"[{cat}] {note}")
                self.list_items.append((cat, i))
