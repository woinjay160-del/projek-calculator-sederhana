import tkinter as tk
import math
import ast
import operator


class Calculator:
    """Kalkulator modern berbasis Tkinter."""

    BG = "#10131C"
    PANEL = "#191E2B"
    DISPLAY = "#202737"
    TEXT = "#F4F6FC"
    MUTED = "#9AA5B8"
    BUTTON = "#272F40"
    BUTTON_HOVER = "#354057"
    ACCENT = "#6C8CFF"
    ACCENT_HOVER = "#829DFF"
    OPERATOR = "#34415B"
    DANGER = "#B94C5A"

    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulator")
        self.root.geometry("520x650")
        self.root.minsize(500, 750)
        self.root.configure(bg=self.BG)

        self.expression = ""
        self.just_calculated = False
        self.display_var = tk.StringVar(value="0")
        self.history_var = tk.StringVar(value="KALKULATOR")

        self.build_ui()
        self.root.bind("<Key>", self.handle_keyboard)

    def build_ui(self):
        outer = tk.Frame(self.root, bg=self.BG, padx=24, pady=22)
        outer.pack(fill="both", expand=True)

        header = tk.Frame(outer, bg=self.BG)
        header.pack(fill="x", pady=(2, 18))

        tk.Label(
            header, text="KALKULATOR", bg=self.BG, fg=self.MUTED,
            font=("Segoe UI", 10, "bold")
        ).pack(side="left")

        tk.Label(
            header, text="●", bg=self.BG, fg="#62D6A5",
            font=("Segoe UI", 10)
        ).pack(side="right")

        display = tk.Frame(outer, bg=self.DISPLAY, padx=24, pady=22)
        display.pack(fill="x", pady=(0, 18))

        tk.Label(
            display, textvariable=self.history_var, bg=self.DISPLAY,
            fg=self.MUTED, font=("Segoe UI", 10), anchor="e"
        ).pack(fill="x", pady=(0, 12))

        self.display_label = tk.Label(
            display, textvariable=self.display_var, bg=self.DISPLAY,
            fg=self.TEXT, font=("Segoe UI", 30, "bold"),
            anchor="e", justify="right"
        )
        self.display_label.pack(fill="x")

        grid = tk.Frame(outer, bg=self.BG)
        grid.pack(fill="both", expand=True)

        # Tombol disusun seperti kalkulator pada umumnya.
        buttons = [
            ("C", "danger"), ("DEL", "utility"), ("(", "utility"), (")", "utility"),
            ("7", "number"), ("8", "number"), ("9", "number"), ("÷", "operator"),
            ("4", "number"), ("5", "number"), ("6", "number"), ("×", "operator"),
            ("1", "number"), ("2", "number"), ("3", "number"), ("−", "operator"),
            ("0", "number"), (".", "number"), ("=", "equal"), ("+", "operator"),
        ]

        for col in range(4):
            grid.grid_columnconfigure(col, weight=1, uniform="cols")
        for row in range(5):
            grid.grid_rowconfigure(row, weight=1, uniform="rows")

        for index, (label, kind) in enumerate(buttons):
            row, col = divmod(index, 4)
            color = {
                "number": self.BUTTON,
                "utility": self.OPERATOR,
                "operator": self.OPERATOR,
                "danger": self.DANGER,
                "equal": self.ACCENT,
            }[kind]
            fg = self.TEXT

            button = tk.Button(
                grid, text=label, command=lambda value=label: self.press(value),
                bg=color, fg=fg, activebackground=self.BUTTON_HOVER,
                activeforeground=self.TEXT, relief="flat", bd=0,
                font=("Segoe UI", 16, "bold" if kind != "number" else "normal"),
                cursor="hand2", takefocus=False
            )
            button.grid(
                row=row, column=col, sticky="nsew",
                padx=6, pady=6, ipadx=4, ipady=10
            )

            hover_color = {
                "number": self.BUTTON_HOVER,
                "utility": "#43516D",
                "operator": "#43516D",
                "danger": "#D15D6A",
                "equal": self.ACCENT_HOVER,
            }[kind]
            button.bind("<Enter>", lambda event, b=button, c=hover_color: b.config(bg=c))
            button.bind("<Leave>", lambda event, b=button, c=color: b.config(bg=c))

        # Tombol fungsi ilmiah di bagian bawah.
        functions = tk.Frame(outer, bg=self.BG)
        functions.pack(fill="x", pady=(12, 0))

        for col in range(5):
            functions.grid_columnconfigure(col, weight=1)

        for col, label in enumerate(("√", "sin", "cos", "tan", "log")):
            btn = tk.Button(
                functions, text=label,
                command=lambda value=label: self.press(value),
                bg=self.PANEL, fg=self.ACCENT,
                activebackground=self.OPERATOR, activeforeground=self.TEXT,
                relief="flat", bd=0, font=("Segoe UI", 11, "bold"),
                cursor="hand2", pady=10
            )
            btn.grid(row=0, column=col, sticky="ew", padx=3)

        tk.Label(
            outer, text="Dibuat oleh • drjooxx",
            bg=self.BG, fg="#657087", font=("Segoe UI", 8)
        ).pack(pady=(13, 0))

    def update_display(self):
        self.display_var.set(self.expression if self.expression else "0")

    def press(self, value):
        if value == "C":
            self.clear()
            return
        if value == "DEL":
            self.delete_last()
            return
        if value == "=":
            self.calculate()
            return

        if self.just_calculated:
            if value in "0123456789.(":
                self.expression = ""
            self.just_calculated = False

        translations = {
            "÷": "/", "×": "*", "−": "-", "√": "sqrt("
        }
        if value in ("sin", "cos", "tan", "log"):
            self.expression += value + "("
        else:
            self.expression += translations.get(value, value)

        self.update_display()

    def clear(self):
        self.expression = ""
        self.history_var.set("KALKULATOR")
        self.just_calculated = False
        self.update_display()

    def delete_last(self):
        self.expression = self.expression[:-1]
        self.just_calculated = False
        self.update_display()

    def safe_calculate(self, expression):
        # Hanya operasi matematika dan fungsi yang diizinkan.
        allowed_functions = {
            "sqrt": math.sqrt,
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "log": math.log10,
        }
        binary_ops = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.Mod: operator.mod,
        }
        unary_ops = {ast.UAdd: operator.pos, ast.USub: operator.neg}

        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value
            if isinstance(node, ast.BinOp) and type(node.op) in binary_ops:
                return binary_ops[type(node.op)](
                    evaluate(node.left), evaluate(node.right)
                )
            if isinstance(node, ast.UnaryOp) and type(node.op) in unary_ops:
                return unary_ops[type(node.op)](evaluate(node.operand))
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                name = node.func.id
                if name in allowed_functions and len(node.args) == 1:
                    return allowed_functions[name](evaluate(node.args[0]))
            raise ValueError("Ekspresi tidak valid")

        return evaluate(tree)

    def calculate(self):
        if not self.expression:
            return
        original = self.expression
        try:
            result = self.safe_calculate(original)
            if isinstance(result, float):
                if not math.isfinite(result):
                    raise ValueError("Hasil tidak valid")
                result_text = f"{result:.12g}"
            else:
                result_text = str(result)

            self.history_var.set(original.replace("*", "×").replace("/", "÷") + " =")
            self.expression = result_text
            self.display_var.set(result_text)
            self.just_calculated = True
        except Exception:
            self.history_var.set("Periksa kembali perhitungan")
            self.display_var.set("Error")
            self.expression = ""
            self.just_calculated = True

    def handle_keyboard(self, event):
        if event.keysym in ("Return", "KP_Enter"):
            self.calculate()
            return "break"
        if event.keysym == "BackSpace":
            self.delete_last()
            return "break"
        if event.keysym == "Escape":
            self.clear()
            return "break"

        if event.char in "0123456789.+-*/()%":
            self.press(event.char)
            return "break"
        if event.char == "^":
            self.press("^")
            return "break"


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
