import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.show()

    def show(self):
        tk.Label(self.root, text="Number 1:").grid(row=0, column=0, padx=10, pady=5)
        self.n1 = tk.Entry(self.root)
        self.n1.grid(row=0, column=1)

        tk.Label(self.root, text="Number 2:").grid(row=1, column=0, padx=10, pady=5)
        self.n2 = tk.Entry(self.root)
        self.n2.grid(row=1, column=1)

        tk.Button(self.root, text="+", width=5, command=self.add).grid(row=2, column=0)
        tk.Button(self.root, text="-", width=5, command=self.sub).grid(row=2, column=1)
        tk.Button(self.root, text="*", width=5, command=self.mul).grid(row=3, column=0)
        tk.Button(self.root, text="/", width=5, command=self.div).grid(row=3, column=1)

        self.result = tk.Label(self.root, text="Result:")
        self.result.grid(row=4, column=0, columnspan=2, pady=10)

    def get_number(self):
        return float(self.n1.get()), float(self.n2.get())

    def format_result(self, value):
        return int(value) if value.is_integer() else value

    def add(self):
        a, b = self.get_number()
        self.result.config(text=f"Result: {self.format_result(a + b)}")

    def sub(self):
        a, b = self.get_number()
        self.result.config(text=f"Result: {self.format_result(a - b)}")

    def mul(self):
        a, b = self.get_number()
        self.result.config(text=f"Result: {self.format_result(a * b)}")

    def div(self):
        a, b = self.get_number()
        if b != 0:
            self.result.config(text=f"Result: {self.format_result(a / b)}")
        else:
            self.result.config(text="Result: Error")
