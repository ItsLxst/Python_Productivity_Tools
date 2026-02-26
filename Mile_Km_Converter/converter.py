from tkinter import *

def calculate():
    km = round(float(entry.get()) * 1.609)
    label_math.config(text=km)

window = Tk()
window.title("Mile to Km Converter")
window.minsize(height=100,width=100)
window.config(padx=20,pady=20)

entry = Entry()
entry.grid(row=0,column=1)

label_mile = Label(text="Miles")
label_mile.grid(row=0,column=2)

label_is_equal = Label(text="is equal to")
label_is_equal.grid(row=1,column=0)

label_math = Label(text=0)
label_math.grid(row=1,column=1)

label_km = Label(text="Km")
label_km.grid(row=1,column=2)

button = Button(text="Calculate",command=calculate)
button.grid(row=2,column=1)

window.mainloop()