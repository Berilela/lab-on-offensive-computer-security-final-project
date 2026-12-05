import tkinter as tk

class dummyClassARP(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#00ffff")
        tk.Label(self, text="Test Frame ARP").pack()

