import tkinter as tk
import random
from theme import BG_MAIN, FG_TEXT, BTN_BG, BTN_FG

class WordGeneratorApp:
    def __init__(self, parent):
        self.top = tk.Toplevel(parent)
        self.top.title("Генератор слов")
        self.top.geometry("500x350")
        self.top.configure(bg=BG_MAIN)

        self.adjectives = ("весёлый", "грустный", "яркий", "мягкий", "быстрый", "ленивый", "умный", "сильный", "тихий", "шумный", "смелый", "добрый", "злой", "большой", "маленький", "тёплый", "холодный", "сладкий", "горький", "красивый")
        self.nouns = ("кот", "пёс", "дом", "лес", "робот", "ученик", "учитель", "ветер", "дождь", "снег", "автобус", "поезд", "самолёт", "стол", "стул", "город", "река", "океан", "цветок", "сад")
        self.verbs = ("бежит", "прыгает", "читает", "рисует", "поёт", "танцует", "спит", "едет", "летит", "думает", "смотрит", "слушает", "готовит", "играет", "строит", "ищет", "находит", "говорит", "смеётся", "гуляет")
        self.all_words = self.adjectives + self.nouns + self.verbs
        self.mode = 1

        tk.Label(self.top, text="Генератор слов", font=("Arial", 18, "bold"), bg=BG_MAIN, fg=FG_TEXT).pack(pady=10)
        self.mode_label = tk.Label(self.top, text="Режим: слово", font=("Arial", 14), bg=BG_MAIN, fg=FG_TEXT)
        self.mode_label.pack(pady=5)
        
        self.result_label = tk.Label(self.top, text="...", font=("Arial", 16), bg=BG_MAIN, fg=FG_TEXT, wraplength=450)
        self.result_label.pack(pady=20)

        btn_cfg = {"bg": BTN_BG, "fg": BTN_FG, "font": ("Arial", 12, "bold"), "width": 20}
        tk.Button(self.top, text="Сменить режим", command=self.switch_mode, **btn_cfg).pack(pady=5)
        tk.Button(self.top, text="Сгенерировать", command=self.generate, **btn_cfg).pack(pady=5)

    def switch_mode(self):
        self.mode = 2 if self.mode == 1 else 1
        self.mode_label.config(text="Режим: предложение" if self.mode == 2 else "Режим: слово")

    def generate(self):
        if self.mode == 1:
            self.result_label.config(text=random.choice(self.all_words))
        else:
            sentence = f"{random.choice(self.adjectives).capitalize()} {random.choice(self.nouns)} {random.choice(self.verbs)}."
            self.result_label.config(text=sentence)