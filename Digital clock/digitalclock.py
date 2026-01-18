import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("Digital Clock")

def time():
    string = strftime('%H:%M:%S %p\n%d-%m-%Y')
    label.config(text=string)
    label.after(1000, time)

label = tk.Label(
    root,
    font=('Calibri', 50, 'bold'),
    background='black',
    foreground='red',
    padx=500,
    pady=500
)

label.pack(anchor='center')

time()
root.mainloop()
