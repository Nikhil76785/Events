from tkinter import *

def convert(event):
    try:
        inches = float(entry.get())
        centimeters = inches * 2.54
        result_label.config(text=f"Length in centimeters: {centimeters:.2f} cm")
    except ValueError:
        result_label.config(text="Please enter a valid number!")

window = Tk()
window.title("Inches to Centimeters Converter")
window.geometry("300x200")

label = Label(window, text="Enter length in inches:")
label.pack(pady=5)

entry = Entry(window)
entry.pack(pady=5)

entry.bind("<Return>", convert)

result_label = Label(window, text="")
result_label.pack(pady=10)

window.mainloop()