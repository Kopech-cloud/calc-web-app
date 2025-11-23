import tkinter as tk
from tkinter import messagebox

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("training_Calculator")
        self.resizable(False, False)

        # Main string to hold what's on the screen
        self.expression = ""

        # --- Display ---
        self.display = tk.Entry(self, font=("Arial", 24), borderwidth=2, relief="solid",
                                justify="right")
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=10)

        # --- Buttons layout ---
        # Each tuple: (text, row, column, width in columns)
        buttons = [
            ("C", 1, 0, 1),
            ("←", 1, 1, 1),
            ("/", 1, 2, 1),
            ("*", 1, 3, 1),

            ("7", 2, 0, 1),
            ("8", 2, 1, 1),
            ("9", 2, 2, 1),
            ("-", 2, 3, 1),

            ("4", 3, 0, 1),
            ("5", 3, 1, 1),
            ("6", 3, 2, 1),
            ("+", 3, 3, 1),

            ("1", 4, 0, 1),
            ("2", 4, 1, 1),
            ("3", 4, 2, 1),
            ("=", 4, 3, 1),

            ("0", 5, 0, 2),
            (".", 5, 2, 1),
        ]

        for (text, row, col, colspan) in buttons:
            btn = tk.Button(
                self,
                text=text,
                font=("Arial", 18),
                width=4 if colspan == 1 else 9,
                height=1,
                command=lambda t=text: self.on_button_click(t)
            )
            btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")

        # Make grid cells expand (optional)
        for i in range(6):
            self.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.grid_columnconfigure(j, weight=1)

    def on_button_click(self, char):
        """Handle button presses."""
        if char == "C":
            self.clear()
        elif char == "←":
            self.backspace()
        elif char == "=":
            self.calculate()
        else:
            # Add character to expression
            self.expression += str(char)
            self.update_display()

    def update_display(self):
        """Update what the user sees on the screen."""
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)

    def clear(self):
        """Clear everything."""
        self.expression = ""
        self.update_display()

    def backspace(self):
        """Delete last character."""
        self.expression = self.expression[:-1]
        self.update_display()

    def calculate(self):
        """Evaluate the expression safely."""
        if not self.expression:
            return
        try:
            # Evaluate only numbers and basic operators
            result = str(eval(self.expression))
            self.expression = result
            self.update_display()
        except Exception:
            messagebox.showerror("Error", "Invalid Expression")
            self.clear()


if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
