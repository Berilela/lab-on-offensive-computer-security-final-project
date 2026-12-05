import tkinter as tk

class dummyClassSSL(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#0000ff")
        tk.Label(self, text="Test Frame SSL").pack()

