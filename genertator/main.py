import tkinter as tk
import xml.etree.ElementTree as ET
import importlib
import os

BG_COLOR = "#1a2a6c"
FG_COLOR = "#ffffff"

class MainEngine:
    def __init__(self, xml_path):
        self.root = tk.Tk()
        self.xml_path = xml_path
        self.load_ui()

    def load_ui(self):
        tree = ET.parse(self.xml_path)
        root_xml = tree.getroot()
        win_cfg = root_xml.find("window")

        self.root.title(win_cfg.get("title"))
        self.root.geometry(f"{win_cfg.get('width')}x{win_cfg.get('height')}")
        self.root.configure(bg=BG_COLOR)

        tk.Label(self.root, text="ГЛАВНОЕ МЕНЮ", font=("Arial", 18, "bold"), 
                 bg=BG_COLOR, fg=FG_COLOR).pack(pady=30)

        for btn in win_cfg.findall("button"):
            tk.Button(
                self.root,
                text=btn.get("text"),
                width=20,
                font=("Arial", 12),
                command=lambda m=btn.get("module"), c=btn.get("class"): self.open_module(m, c)
            ).pack(pady=10)

    def open_module(self, module_name, class_name):
        try:
            module = importlib.import_module(f"modules.{module_name}")
            app_class = getattr(module, class_name)
            app_class(self.root)
        except Exception as e:
            print(f"Ошибка загрузки: {e}")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    # Проверка пути к XML
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config = os.path.join(script_dir, "ui_layout.xml")
    
    app = MainEngine(config)
    app.run()