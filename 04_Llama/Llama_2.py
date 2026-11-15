import tkinter as tk
from tkinter import filedialog
import datetime

class MemoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ひとこと種🌱")
        self.root.geometry("300x200")

        self.text_area = tk.Text(self.root, width=30, height=10)
        self.text_area.pack(fill=tk.BOTH, expand=True)

        self.entry_field = tk.Entry(self.root, width=20)
        self.entry_field.pack(fill=tk.X)

        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(fill=tk.X)

        self.save_button = tk.Button(self.button_frame, text="Save", command=self.save_memo)
        self.save_button.pack(side=tk.LEFT)

        self.load_button = tk.Button(self.button_frame, text="Load", command=self.load_memo)
        self.load_button.pack(side=tk.LEFT)

        self.clear_button = tk.Button(self.button_frame, text="Clear", command=self.clear_text)
        self.clear_button.pack(side=tk.LEFT)

        self.load_memo()

    def save_memo(self):
        memo = self.text_area.get("1.0", "end-1c")
        date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("memo.txt", "a") as f:
            f.write(f"{date} - {memo}\n")
        self.text_area.delete("1.0", "end")

    def load_memo(self):
        try:
            with open("memo.txt", "r") as f:
                text = f.read()
                self.text_area.insert("1.0", text)
        except FileNotFoundError:
            pass

    def clear_text(self):
        self.text_area.delete("1.0", "end")

root = tk.Tk()
app = MemoApp(root)
root.mainloop()

