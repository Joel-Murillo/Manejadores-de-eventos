import tkinter as tk
from tkinter import messagebox

class TaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas")
        self.root.geometry("400x400")

        # Lista de tareas (tuplas: texto, estado)
        self.tasks = []

        # Entrada de texto
        self.entry = tk.Entry(root, font=("Arial", 12))
        self.entry.pack(pady=10, padx=10, fill=tk.X)

        # Botones
        frame_buttons = tk.Frame(root)
        frame_buttons.pack(pady=5)

        self.btn_add = tk.Button(frame_buttons, text="Añadir", command=self.add_task)
        self.btn_add.grid(row=0, column=0, padx=5)

        self.btn_complete = tk.Button(frame_buttons, text="Completar", command=self.complete_task)
        self.btn_complete.grid(row=0, column=1, padx=5)

        self.btn_delete = tk.Button(frame_buttons, text="Eliminar", command=self.delete_task)
        self.btn_delete.grid(row=0, column=2, padx=5)

        # Lista de tareas
        self.listbox = tk.Listbox(root, font=("Arial", 12), selectbackground="#a6a6a6")
        self.listbox.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Atajos de teclado
        self.root.bind("<Return>", lambda event: self.add_task())
        self.root.bind("<c>", lambda event: self.complete_task())
        self.root.bind("<Delete>", lambda event: self.delete_task())
        self.root.bind("<Escape>", lambda event: self.root.quit())

    def add_task(self):
        task_text = self.entry.get().strip()
        if task_text:
            self.tasks.append((task_text, False))
            self.entry.delete(0, tk.END)
            self.update_listbox()
        else:
            messagebox.showwarning("Advertencia", "Escribe una tarea.")

    def complete_task(self):
        try:
            index = self.listbox.curselection()[0]
            text, status = self.tasks[index]
            self.tasks[index] = (text, True)
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Advertencia", "Selecciona una tarea.")

    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            del self.tasks[index]
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Advertencia", "Selecciona una tarea.")

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for i, (task, completed) in enumerate(self.tasks):
            if completed:
                self.listbox.insert(tk.END, f"✔ {task}")
                self.listbox.itemconfig(i, fg="gray")
            else:
                self.listbox.insert(tk.END, f"✗ {task}")
                self.listbox.itemconfig(i, fg="black")

# Ejecutar aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskApp(root)
    root.mainloop()