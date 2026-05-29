import random
import tkinter as tk
from theme import BG_MAIN, FG_TEXT, BTN_BG, BTN_FG, ACCENT_COLOR

class WisdomApp:
    def __init__(self, parent):
        self.top = tk.Toplevel(parent)
        self.top.title("Мудрость дня")
        self.top.geometry("600x520")
        self.top.configure(bg=BG_MAIN)

        self.disliked_quotes = []
        self.all_quotes = [
            {"text": "Ничто так не мешает роману, как чувство юмора у женщины или отсутствие его у мужчины.", "author": "Оскар Уайльд"},
            {"text": "Будь собой, остальные роли заняты.", "author": "Оскар Уайльд"},
            {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь планы.", "author": "Джон Леннон"},
            {"text": "Логика может привести вас от пункта А к пункту Б, а воображение — куда угодно.", "author": "Альберт Эйнштейн"},
            {"text": "Единственный способ делать великие дела — любить то, что вы делаете.", "author": "Стив Джобс"},
            {"text": "Никогда не спорьте с дураками. Они опустят вас до своего уровня и задавят опытом.", "author": "Марк Твен"},
            {"text": "Успех — это способность идти от одной неудачи к другой, не теряя энтузиазма.", "author": "Уинстон Черчилль"},
            {"text": "Всё, что можно представить — реально.", "author": "Пабло Пикассо"},
            {"text": "Счастье не в том, чтобы делать всегда то, что хочешь, а в том, чтобы всегда хотеть того, что делаешь.", "author": "Лев Толстой"}
        ]
        
        self.current_quote = None

        # Интерфейс
        tk.Label(self.top, text="Мудрость:", font=("Verdana", 24, "bold"), bg=BG_MAIN, fg=FG_TEXT).pack(pady=20)
        
        self.ql = tk.Label(self.top, text="", font=("Georgia", 14), bg=BG_MAIN, fg=FG_TEXT, wraplength=500, justify="center")
        self.ql.pack(pady=10, padx=20)
        
        self.al = tk.Label(self.top, text="", font=("Georgia", 12, "italic"), bg=BG_MAIN, fg=ACCENT_COLOR)
        self.al.pack(pady=5)

        # Метка для уведомлений (вместо всплывающих окон)
        self.status_label = tk.Label(self.top, text="", font=("Arial", 10), bg=BG_MAIN, fg="#2ecc71")
        self.status_label.pack(pady=5)

        tk.Button(self.top, text="Следующая мудрость", command=self.show_new, 
                  bg=BTN_BG, fg=BTN_FG, font=("Arial", 12, "bold")).pack(pady=15)

        rate_frame = tk.Frame(self.top, bg=BG_MAIN)
        rate_frame.pack(pady=10)

        tk.Button(rate_frame, text="👍 Нравится", command=self.like, 
                  bg="#2ecc71", fg="white", width=12).pack(side="left", padx=10)
        
        tk.Button(rate_frame, text="👎 Больше не показывать", command=self.dislike, 
                  bg="#e74c3c", fg="white", width=20).pack(side="left", padx=10)

        self.show_new()

    def show_new(self):
        available_quotes = [q for q in self.all_quotes if q['text'] not in self.disliked_quotes]

        if not available_quotes:
            self.ql.config(text="Вы скрыли все доступные мудрости!")
            self.al.config(text="")
            return

        self.current_quote = random.choice(available_quotes)
        self.ql.config(text=self.current_quote["text"])
        self.al.config(text=f"— {self.current_quote['author']}")

    def like(self):
        if self.current_quote:
            # Показываем текст в самом окне
            self.status_label.config(text="Рады, что вам понравилось!", fg="#2ecc71")
            # Скрываем надпись через 2 секунды
            self.top.after(2000, lambda: self.status_label.config(text=""))
            self.show_new()

    def dislike(self):
        if self.current_quote:
            self.disliked_quotes.append(self.current_quote['text'])
            self.status_label.config(text="Цитата скрыта", fg="#e74c3c")
            self.top.after(2000, lambda: self.status_label.config(text=""))
            self.show_new()