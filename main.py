import tkinter as tk
from calculator.ui import CalculatorUI

def main():
    root = tk.Tk()
    app = CalculatorUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
