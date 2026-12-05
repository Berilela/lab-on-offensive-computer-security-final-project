import tkinter as tk

class dummyClassNetUtil(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#00ff00")
        tk.Label(self, text="Test Frame NetUtil").pack()

