# Window version using Tkinter. Run: python gui.py
from tkinter import Tk, Frame, Label, Entry, Button
from actions import ACTIONS
import part_d

widgets = []        # form widgets now on screen


def open_form(name, function, inputs):
    for widget in widgets:
        widget.destroy()
    widgets.clear()
    output.config(text="")
    entries = []
    for text in [name] + inputs:
        widgets.append(Label(form, text=text))
        widgets[-1].pack()
        if text != name:
            entries.append(Entry(form, width=40))
            widgets.append(entries[-1])
            entries[-1].pack()

    def run():
        output.config(text=function(*[e.get().strip() for e in entries]))
        part_d.save()   # auto-save

    widgets.append(Button(form, text="OK", command=run))
    widgets[-1].pack(pady=5)


window = Tk()
window.title("SafeRoute")
window.geometry("1000x700")

menu = Frame(window)
menu.pack(side="left", fill="y")
for name, function, inputs in ACTIONS:
    Button(menu, text=name, width=22, pady=0,
           command=lambda n=name, f=function, i=inputs: open_form(n, f, i)).pack()

form = Frame(window)
form.pack(pady=10)
output = Label(window, justify="left", wraplength=750)
output.pack(padx=10)

part_d.load()
window.mainloop()
