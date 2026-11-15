import sys
import tkinter as tk
from tkinter import scrolledtext, messagebox
import datetime
import os
import pandas as pd
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_FILE = os.path.join(BASE_DIR, "notes.csv")


class NoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ひとこと種🌱")

        self.note_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state=tk.NORMAL)
        self.note_area.pack(expand=True, fill=tk.BOTH)

        self.history_label = tk.Label(root, text="履歴:")
        self.history_label.pack()

        self.history_frame = tk.Frame(root)
        self.history_frame.pack()

        self.save_button = tk.Button(root, text="保存", command=self.save_note)
        self.save_button.pack()

        self.load_button = tk.Button(root, text="読み込み", command=self.load_note)
        self.load_button.pack()

        self.clear_button = tk.Button(root, text="クリア", command=self.clear_note)
        self.clear_button.pack()

        self.load_history_button = tk.Button(root, text="履歴を読み込み", command=self.load_history)
        self.load_history_button.pack()

        self.notes_df = pd.DataFrame(columns=["Date", "Note"])
        self.load_history()

    def save_note(self):
        note = self.note_area.get("1.0", tk.END).strip()
        if note:
            current_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.notes_df = pd.concat(
    [
        self.notes_df,
        pd.DataFrame([{"Date": current_date, "Note": note}])
    ],
    ignore_index=True
)
            self.notes_df.to_csv(CSV_FILE, index=False)
            messagebox.showinfo("保存完了", "メモが正常に保存されました。")
            self.note_area.delete("1.0", tk.END)

    def load_note(self):
        if os.path.exists(CSV_FILE):
            self.notes_df = pd.read_csv(CSV_FILE)
            self.update_history_frame()
        else:
            messagebox.showerror("エラー", "メモが存在しません。")

    def clear_note(self):
        self.note_area.delete("1.0", tk.END)

    def load_history(self):
        try:
            self.notes_df = pd.read_csv(CSV_FILE)
            self.update_history_frame()
        except FileNotFoundError:
            messagebox.showinfo("情報", "メモの履歴がありません。")
 

    def update_history_frame(self):
        # Frame内にある過去のウィジェットを削除
        for widget in self.history_frame.winfo_children():
            widget.destroy()

        # CSVから読み込んだメモを表示
        for index, row in self.notes_df.iterrows():
            note_text = f"{row['Date']}: {row['Note']}"
            tk.Label(
                self.history_frame,
                text=note_text,
                anchor="w",
                justify=tk.LEFT
            ).pack(fill=tk.X)


    
if __name__ == "__main__":
    root = tk.Tk()
    app = NoteApp(root)
    root.mainloop()