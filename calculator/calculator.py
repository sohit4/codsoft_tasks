from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("300x250")

Label(root, text="Simple Calculator").pack()

Label(root, text="First Number").pack()
e1 = Entry(root)
e1.pack()

Label(root, text="Second Number").pack()
e2 = Entry(root)
e2.pack()

result = Label(root, text="Result = ")
result.pack()


def add():
    a = float(e1.get())
    b = float(e2.get())
    result.config(text="Result = " + str(a + b))


def sub():
    a = float(e1.get())
    b = float(e2.get())
    result.config(text="Result = " + str(a - b))


def mul():
    a = float(e1.get())
    b = float(e2.get())
    result.config(text="Result = " + str(a * b))


def div():
    a = float(e1.get())
    b = float(e2.get())

    if b == 0:
        result.config(text="Cannot divide by 0")
    else:
        result.config(text="Result = " + str(a / b))


Button(root, text="Add", command=add).pack()
Button(root, text="Subtract", command=sub).pack()
Button(root, text="Multiply", command=mul).pack()
Button(root, text="Divide", command=div).pack()

root.mainloop()