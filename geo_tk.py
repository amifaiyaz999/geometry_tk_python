from tkinter import *
root = Tk()
root.title('login app')
root.geometry('400x500')

frame = Frame(master = root,height=300,width = 360 , bg = "#a2fb9e" )

lbl1 = Label(frame,text = 'Full name',bg = "#196805",fg = "white",width =12)
lbl2 = Label(frame,text = 'email id',bg = "#196805",fg = "white",width =12)
lbl3 = Label(frame,text = 'enter passwrd',bg = "#196805",fg = "white",width =12)
lbl4 = Label(frame,text = 'enter your birth year',bg = "#196805",fg = "white",width =12)

name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame ,show = "*")
b_y = Entry(frame)
def display():
    name = name_entry.get()
    greet = "hey" + name
    message = "\ncongratulation for your new account!"
    age = f"\nYour age is {2026-int(b_y.get())}"
    textbox.insert(END,greet)
    textbox.insert(END,message)
    textbox.insert(END,age)

textbox = Text(bg ="#B9F293",fg = "black")
btn = Button(text = "create acc",command = display , bg = "#1C4905",fg ="yellow")

frame.place(x = 20,y = 0)
lbl1.place(x=20,y = 20)
name_entry.place(x = 150,y= 20)
lbl2.place(x = 20,y = 80)
email_entry.place(x=150,y = 80)
lbl3.place(x = 20,y=140)
pass_entry.place(x = 150, y =140)

lbl4.place(x=20,y=180)
b_y.place(x=150, y =180)
btn.place(x=130,y=210)
textbox.place(y=250)

root.mainloop()
