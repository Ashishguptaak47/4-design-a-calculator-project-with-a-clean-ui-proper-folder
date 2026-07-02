import tkinter as tk
from calculator.engine import calculate

class CalculatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("360x520")
        self.root.configure(bg="#1e1e24")
        self.root.minsize(320, 450)

        self.expression = ""

        # Row/Column configuration for responsive sizing
        self.root.rowconfigure(0, weight=2)
        for i in range(1, 6):
            self.root.rowconfigure(i, weight=1)
        for j in range(4):
            self.root.columnconfigure(j, weight=1)

        self.display_var = tk.StringVar(value="0")
        self.create_display()
        self.create_buttons()
        self.bind_keys()

    def create_display(self):
        display_frame = tk.Frame(self.root, bg="#1e1e24")
        display_frame.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=12, py=12)
        display_frame.rowconfigure(0, weight=1)
        display_frame.columnconfigure(0, weight=1)

        self.display_label = tk.Label(
            display_frame,
            textvariable=self.display_var,
            anchor="e",
            bg="#2a2b36",
            fg="#ffffff",
            font=("Helvetica", 28, "bold"),
            padx=15,
            pady=15
        )
        self.display_label.grid(row=0, column=0, sticky="nsew")

    def create_buttons(self):
        # Layout definition: (Text, Row, Column, Background Color, Foreground Color)
        buttons = [
            ('C', 1, 0, '#5f5f5f', '#ffffff'), 
            ('√', 1, 1, '#5f5f5f', '#ffffff'), 
            ('%', 1, 2, '#5f5f5f', '#ffffff'), 
            ('÷', 1, 3, '#ff9f0a', '#ffffff'),
            ('7', 2, 0, '#333333', '#ffffff'), 
            ('8', 2, 1, '#333333', '#ffffff'), 
            ('9', 2, 2, '#333333', '#ffffff'), 
            ('×', 2, 3, '#ff9f0a', '#ffffff'),
            ('4', 3, 0, '#333333', '#ffffff'), 
            ('5', 3, 1, '#333333', '#ffffff'), 
            ('6', 3, 2, '#333333', '#ffffff'), 
            ('-', 3, 3, '#ff9f0a', '#ffffff'),
            ('1', 4, 0, '#333333', '#ffffff'), 
            ('2', 4, 1, '#333333', '#ffffff'), 
            ('3', 4, 2, '#333333', '#ffffff'), 
            ('+', 4, 3, '#ff9f0a', '#ffffff'),
            ('0', 5, 0, '#333333', '#ffffff'), 
            ('.', 5, 1, '#333333', '#ffffff'), 
            ('⌫', 5, 2, '#333333', '#ffffff'), 
            ('=', 5, 3, '#ff9f0a', '#ffffff')
        ]

        for (text, row, col, bg, fg) in buttons:
            btn = tk.Button(
                self.root,
                text=text,
                bg=bg,
                fg=fg,
                font=("Helvetica", 16, "bold"),
                bd=0,
                activebackground="#4a4a4a" if bg != '#ff9f0a' else "#e08e0b",
                activeforeground="#ffffff",
                command=lambda t=text: self.on_button_click(t)
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=2, py=2)

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.display_var.set("0")
        elif char == '⌫':
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression if self.expression else "0")
        elif char == '=':
            result = calculate(self.expression)
            self.display_var.set(result)
            if "Error" in result:
                self.expression = ""
            else:
                self.expression = result
        else:
            # Clear basic zero default states if standard text enters
            if self.expression == "" and char in "0123456789√":
                self.expression = char
            else:
                self.expression += char
            self.display_var.set(self.expression)

    def bind_keys(self):
        self.root.bind("<Key>", self.on_key_press)

    def on_key_press(self, event):
        char = event.char
        keysym = event.keysym

        if char in "0123456789.+-":
            self.on_button_click(char)
        elif char == "*":
            self.on_button_click("×")
        elif char == "/":
            self.on_button_click("÷")
        elif keysym == "Return":
            self.on_button_click("=")
        elif keysym in ("BackSpace", "Delete"):
            self.on_button_click("⌫")
        elif keysym == "Escape":
            self.on_button_click("C")
