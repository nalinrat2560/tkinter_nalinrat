import tkinter as tk
from tkinter import simpledialog, messagebox
from your_project import Calculator

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tkinter Project")
        self.root.geometry("400x300")
        self.show_hello()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_hello(self):
        self.clear()
        tk.Label(
            self.root,
            text="Hello, Tkinter!",
            font=("Arial", 14)
        ).pack(expand=True)

        self.root.after(2000, self.show_name_dialog) #เด้งเข้าหน้า name

    def show_name_dialog(self):
        name = simpledialog.askstring(
            "Name Prompt",
            "What's your name?"
        )

        if name:
            messagebox.showinfo("Hello", f"Hello, {name}")
            self.show_calculator()
        else:
            messagebox.showwarning("Warning", "No name entered")
            self.show_calculator()

    def show_calculator(self):
        self.clear()
        Calculator(self.root)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    App().run()
