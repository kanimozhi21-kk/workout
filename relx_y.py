import tkinter
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from PIL import ImageTk,Image

root=Tk()
root.geometry("500x500")
frame=Frame(root,width=100,height=100)
frame.pack()
frame.place(anchor="e",relx=0.5)
img=ImageTk.PhotoImage(Image.open("photo.jpg"))
label=Label(frame,image=img)
label.pack()

c1=Entry(root)
c1.place(relx=0.2,rely=0.6)
a=Label(root,text="fristname:")
a.place(relx=0.05,rely=0.5)
a=Label(root,text="surname:")
a.place(relx=0.05,rely=0.6)
a=Label(root,text="mail:")
a.place(relx=0.05,rely=0.7)
a=Label(root,text="phone:")
a.place(relx=0.05,rely=0.8)

a1=Entry(root)
a1.place(relx=0.2,rely=0.5)
b1=Entry(root)
b1.place(relx=0.2,rely=0.7)
d1=Entry(root)
d1.place(relx=0.2,rely=0.8)

R=Label(root,text="gender:")
R.place(relx=0.5,rely=0.5)
var=IntVar
R1=Radiobutton(root,text="male",variable=var,value=1)
R1.place(relx=0.6,rely=0.5)
R2=Radiobutton(root,text="female",variable=var,value=2)
R2.place(relx=0.7,rely=0.5)

combo1=Label(root,text="place:")
combo1.place(relx=0.5,rely=0.6)
Combo=ttk.Combobox(root,values=["mayilai","thanjai","chennai","thiruvai"])
Combo.place(relx=0.6,rely=0.6)
text1=Label(root,text="message:")
text1.place(relx=0.5,rely=0.7)
text2=Label(root,height=2,width=18)
text2.place(relx=0.6,rely=0.7)

def kani(name):
    messagebox.showwarning("workdone",name)
B1=Button(root,text="done",command=lambda:kani(a1.get()))
B1.place(relx=0.7,rely=0.9)
root.mainloop()


