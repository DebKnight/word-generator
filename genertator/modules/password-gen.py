import secrets
import string
import tkinter as tk
from tkinter import messagebox
from theme import BG_MAIN, FG_TEXT, BTN_BG, BTN_FG, ACCENT_COLOR

class PasswordApp:
    def __init__(self, parent):
        self.top = tk.Toplevel(parent)
        self.top.title("Генератор паролей")
        self.top.geometry("400x320")
        self.top.configure(bg=BG_MAIN)

        tk.Label(self.top, text="Длина (6-16):", bg=BG_MAIN, fg=FG_TEXT).pack(pady=(20, 5))
        self.len_e = tk.Entry(self.top, justify="center", width=10)
        self.len_e.insert(0, "12")
        self.len_e.pack()

        tk.Button(self.top, text="Создать", command=self.generate, bg=BTN_BG, fg=BTN_FG, font=("Arial", 10, "bold")).pack(pady=15)

        self.res_var = tk.StringVar()
        self.res_entry = tk.Entry(self.top, textvariable=self.res_var, justify="center", 
                                  state="readonly", width=25, font=("Consolas", 14), 
                                  fg=BTN_FG, readonlybackground="white")
        self.res_entry.pack(pady=10)

        tk.Button(self.top, text="📋 Копировать", command=self.copy, bg=ACCENT_COLOR, fg="white").pack(pady=5)

    def generate(self):
        try:
            length = int(self.len_e.get())
            if not (6 <= length <= 16): raise ValueError
            chars = string.ascii_letters + string.digits + string.punctuation
            while True:
                pwd = ''.join(secrets.choice(chars) for _ in range(length))
                if (any(c.islower() for c in pwd) and any(c.isupper() for c in pwd) and 
                    any(c.isdigit() for c in pwd) and any(c in string.punctuation for c in pwd)):
                    self.res_var.set(pwd)
                    break
        except: messagebox.showerror("Ошибка", "Число от 6 до 16!")

    def copy(self):
        if self.res_var.get():
            self.top.clipboard_clear()
            self.top.clipboard_append(self.res_var.get())
            messagebox.showinfo("OK", "Пароль скопирован!")