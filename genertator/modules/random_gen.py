import tkinter as tk
from tkinter import messagebox
import random
from theme import BG_MAIN, FG_TEXT, BTN_BG, BTN_FG

class RandomGeneratorApp:
    def __init__(self, parent):
        self.top = tk.Toplevel(parent)
        self.top.title("Генератор чисел")
        self.top.geometry("300x250")
        self.top.configure(bg=BG_MAIN)
        self.top.resizable(False, False)

        label_style = {"bg": BG_MAIN, "fg": FG_TEXT, "font": ("Arial", 10)}

        tk.Label(self.top, text="От:", **label_style).pack(pady=5)
        self.entry_start = tk.Entry(self.top, justify='center')
        self.entry_start.insert(0, "1")
        self.entry_start.pack()

        tk.Label(self.top, text="До:", **label_style).pack(pady=5)
        self.entry_end = tk.Entry(self.top, justify='center')
        self.entry_end.insert(0, "100")
        self.entry_end.pack()

        tk.Button(self.top, text="Сгенерировать", command=self.show_result, 
                  bg=BTN_BG, fg=BTN_FG, font=("Arial", 10, "bold")).pack(pady=20)

        self.label_result = tk.Label(self.top, text="—", font=("Arial", 24, "bold"), 
                                     bg=BG_MAIN, fg=FG_TEXT)
        self.label_result.pack()

    def show_result(self):
        try:
            start, end = int(self.entry_start.get()), int(self.entry_end.get())
            if start > end:
                messagebox.showerror("Ошибка", "Начало > Конца")
                return
            self.label_result.config(text=str(random.randint(start, end)))
        except ValueError:
            messagebox.showerror("Ошибка", "Введите числа")