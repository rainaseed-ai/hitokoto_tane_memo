import tkinter as tk
import datetime
import os
import requests

class MemoApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ひとこと種")
        self.root.geometry("300x200")

        self.text_area = tk.Text(self.root, width=30, height=10)
        self.text_area.pack()

        self.entry_field = tk.Entry(self.root, width=30)
        self.entry_field.pack()

        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack()

        self.save_button = tk.Button(self.button_frame, text="Save", command=self.save_memo)
        self.save_button.pack(side=tk.LEFT)

        self.history_button = tk.Button(self.button_frame, text="History", command=self.show_history)
        self.history_button.pack(side=tk.LEFT)

        self.root.mainloop()

    def save_memo(self):
        memo_text = self.entry_field.get()
        if memo_text:
            current_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            memo_text = f"[{current_date}] {memo_text}\n"
            with open("memo.txt", "a") as f:
                f.write(memo_text)
            self.entry_field.delete(0, tk.END)

    def show_history(self):
        history_text = ""
        with open("memo.txt", "r") as f:
            for line in f.readlines():
                history_text += line
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.INSERT, history_text)

    def get_llm_response(self, memo_text):
        # REST APIを使用して、LLMに問い合わせを行う
        url = "[https://example.com/llm](https://example.com/llm)"
        headers = {"Content-Type": "text/plain"}
        data = {"text": memo_text}
        response = requests.post(url, headers=headers, json=data)
        return response.json()

    def save_response(self, memo_text, response):
        # 返事を一緒に保存する
        with open("memo.txt", "a") as f:
            f.write(f"[Response] {response}\n")

if __name__ == "__main__":
    app = MemoApp()