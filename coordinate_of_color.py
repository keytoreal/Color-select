from tkinter import *
root = Tk()
root.geometry('570x300')


def color(value):
    red = r.get()
    blue = b.get()
    green = g.get()
    c = f'#{red:02x}{green:02x}{blue:02x}'
    d = f'#{255-red:02x}{255-green:02x}{255-blue:02x}'
    lab.config(bg=c, text=c, fg=d)


fr = LabelFrame(text='цвет', width=250, height=250)
f1 = LabelFrame(text='название', width=250, height=250)
e = Entry(f1)
lab = Label(f1, width=16, height=8, bg='black', fg='white')
r = Scale(fr, to=255, orient=HORIZONTAL, label='красный', fg='red', activebackground='red', length=225, command=color)
b = Scale(fr, to=255, orient=HORIZONTAL, label='синий', fg='blue', activebackground='blue', length=225, command=color)
g = Scale(fr, to=255, orient=HORIZONTAL, label='зелёный', fg='green', activebackground='green', length=225, command=color)
fr.place(x=20, y=20)
f1.place(x=300, y=20)
lab.place(x=55, y=40)
r.place(x=2, y=5)
b.place(x=2, y=70)
g.place(x=2, y=135)
root.mainloop()
