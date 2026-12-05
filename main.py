import tkinter as tk
from loader import Loader

root = tk.Tk()
root.geometry("600x400")

currId = 0
currentFrame = None
frameCount = None

container = tk.Frame(root)
l = Loader("src/modules", container)

def toolCycle(dir=1):
    global currId
    global currentFrame
    global frameCount
    currId += dir
    if(currId < 0):
        currId = 0
    if(currId > frameCount - 1):
        currId = frameCount - 1
    currentFrame.pack_forget()
    currentFrame = l.toolInstances[currId]
    currentFrame.pack(fill="both", expand=True)

def toolCycleL():
    toolCycle(1)

def toolCycleR():
    toolCycle(-1)


buttonCont = tk.Frame(container)
btn = tk.Button(buttonCont, text = "<--", command=toolCycleL)
btn.grid(column=0, row=0)
label = tk.Label(buttonCont, text= "Select Tool")
label.grid(column=1, row=0)
btn = tk.Button(buttonCont, text = "-->", command=toolCycleR)
btn.grid(column=2, row=0)


frameCount = len(l.toolInstances)

buttonCont.pack()
container.pack(fill="both", expand=True)

print("imported classes:")
print(l.toolNames)

currentFrame = l.toolInstances[0]
currentFrame.pack()

root.mainloop()