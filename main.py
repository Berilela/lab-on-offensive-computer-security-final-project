import tkinter as tk
from loader import Loader

root = tk.Tk()
root.geometry("600x400")


def toolCycle(dir=1):
    pass

def toolCycleL():
    toolCycle(1)

def toolCycleR():
    toolCycle(-1)

btn = tk.Button(root, text = "<--", command=toolCycleL)
btn.grid(column=0, row=0)
label = tk.Label(root, text= "Select Tool")
label.grid(column=1, row=0)
btn = tk.Button(root, text = "-->", command=toolCycleR)
btn.grid(column=2, row=0)

l = Loader("src/modules")

print("imported classes:")
print(l.toolNames)

root.mainloop()