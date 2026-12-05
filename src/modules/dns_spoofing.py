import tkinter as tk

class dummyClassDNS(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#ff0000")
        tk.Label(self, text="Test Frame DNS").pack()

