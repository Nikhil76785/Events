from tkinter import messagebox
from tkinter import *

window = Tk()
window.title("Message Box")
window.geometry("200x200")

def message():
    messagebox.showwarning("Alert", "Stop! Virus Found!")

button = Button(window, text="Scan For Virus", command=message)
button.place(x=40, y=80)

def message2():
    messagebox.showinfo("Info", "This is a Virus Scanner")

button2 = Button(window, text="About", command=message2)
button2.place(x=60, y=120)


window.mainloop()