from tkinter import *
root = Tk()
root.geometry("500x300")
root.config(background = "pink")
root.title("Create")

l1 = Label(root, text = "Pick a template")
l1.config(background = "light green")
l1.pack()
e1 = Entry(root)
e1.pack()
e1.config(background = "tan")

l2 = Label(root, text = "Name your project")
l2.pack()
l2.config(background = "light green")
e2 = Entry(root)
e2.pack()
e2.config(background = "tan")

b1 = Button(root, text = "Create")
b1.pack()
b1.config(background = "light green")

root.mainloop()