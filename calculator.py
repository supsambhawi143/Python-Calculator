#-----Python calculator using Tkinter-----

import math
import tkinter as tk
from tkinter import messagebox
from collections import deque

#----Basic Arithmetic Functions---------

def add(a, b):
    #Return sum of two numbers
    return a + b

def subtract(a, b):
    #Return difference of two numbers
    return a - b

def multiply(a, b):
    #Return product of two numbers
    return a * b

def divide(a, b):
    #Return division of two numbers. Raise error if divided by zero
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def power(a, b):
    #Return the raise to the power of b
    return a ** b

def modulus(a, b):
    #Return the remainder of division
    if b == 0:
        raise ZeroDivisionError("Cannot perform modulus with zero.")
    return a % b

def square_root(a):
    #Return the square root of a number
    if a < 0:
        raise ValueError("Cannot take square root of a negative number.")
    return math.sqrt(a)


#----------Calculator class---------
class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("320x550")
        self.root.resizable(False, False)

        #Deque stores previous calculations (last 10)
        self.history = deque(maxlen=10)
        self.create_widgets()
    
    def create_widgets(self):
        self.entry = tk.Entry(self.root, font=("Arial", 18), borderwidth=5, relief="ridge", justify="right")
        self.entry.grid(row=0, column=0, columnspan=4, pady=10, padx=10, ipady=10)

        #Button layout grid
        btn_texts = [
            ("7", "8", "9", "/"),
            ("4", "5", "6", "*"),
            ("1", "2", "3", "-"),
            ("0", ".", "^", "+"),
            ("√", "%", "C", "="),
        ]

        #Create buttons using nested loops
        for r, row in enumerate(btn_texts, start=1):
            for c, text in enumerate(row):
                tk.Button(self.root, text=text, font=("Arial", 16), width=5, height=2,
                          command=lambda t=text: self.on_button_click(t)).grid(row=r, column=c, padx=3, pady=3)
            
            #History button
            tk.Button(self.root, text="History", font=("Arial", 14), bg="lightgray",
                      command=self.show_history).grid(row=6, column=0, columnspan=4, sticky="we", padx=10, pady=5)

            #Clear history button
        tk.Button(self.root, text="Clear History", font=("Arial", 12), bg="lightgray",
                  command=self.clear_history).grid(row=8, column=0, columnspan=4, sticky="we", padx=10, pady=5)



        #------Button functions-------
    def on_button_click(self, char):
        if char == "C":
            self.entry.delete(0, tk.END)
        elif char == "=":
            self.calculate()
        elif char == "√":
            try:
                value = float(self.entry.get())
                result = square_root(value)
                expression = f"√{value} = {result}"
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
                self.history.append(expression)
            except Exception as e:
                messagebox.showerror("Error", str(e))
        else:
            self.entry.insert(tk.END, char)

        #-------Calculation-------------
    def calculate(self):
        try:
            expr = self.entry.get().replace("^", "**")
            result = eval(expr)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.history.append(f"{expr.replace('**', '^')} = {result}")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        

        #---------History management-------------
    def show_history(self):
        if not self.history:
            messagebox.showinfo("History", "No previous calculations.")
        else:
            msg = "\n".join(list(self.history))
            messagebox.showinfo("Calculation History", msg)

    def clear_history(self):
        self.history.clear()
        self.history_box.config(state="normal")
        self.history_box.delete(1.0, tk.END)
        self.history_box.config(state="disabled")

    #--------Main application loop--------
if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()