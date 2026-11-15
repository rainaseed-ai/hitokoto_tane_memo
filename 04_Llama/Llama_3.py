import subprocess

def get_llm_response(self, memo):
    command = f"python -c 'import llm; print(llm.get_response(memo))'"
    response = subprocess.check_output(command, shell=True)
    return response.decode("utf-8")

def save_memo(self):
    memo = self.text_area.get("1.0", "end-1c")
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("memo.txt", "a") as f:
        f.write(f"{date} - {memo}\n")
    self.text_area.delete("1.0", "end")
    response = self.get_llm_response(memo)
    self.text_area.insert("1.0", f"{response}\n")
def save_memo(self):
    memo = self.text_area.get("1.0", "end-1c")
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("memo.txt", "a") as f:
        f.write(f"{date} - {memo}\n")
    self.text_area.delete("1.0", "end")
    response = self.get_llm_response(memo)
    self.text_area.insert("1.0", f"{response}\n")
    with open("memo.txt", "a") as f:
        f.write(f"{response}\n")    