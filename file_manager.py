import os

class System_File_Handle:
    def __init__(self, history):
        self.history = history
        self._init_create()

    def _init_create(self):
        if not os.path.exists(self.history):
            open(self.history, "w").close()

    def save_history(self, teks):
        with open(self.history, "a") as f:
             f.write(teks + "\n")

    def read_history(self):
        print("<<<< HISTORY >>>>")
        with open(self.history, "r") as f:
             nomor = 1
             for baris in f:
                 print(f"{nomor}) {baris}", end="")
                 nomor += 1
             print("=================")

    def reset_all_history(self):
        open(self.history, "w").close()

    def deleted_choice_history(self, index):
        with open(self.history, "r") as f:
             line = f.readlines()
        del line[index]
        with open(self.history, "w") as f:
             f.writelines(line)
             return "delete successful"

