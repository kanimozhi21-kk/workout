from tkinter import*
r=Tk()
r.geometry("400x300")

Label(r,text="Tamil").place(relx=0.1,rely=0.25)
m1=Entry(r)
m1.place(relx=0.29,rely=0.26)

Label(r,text="Tamil").place(relx=0.1,rely=0.30)
m2=Entry(r)
m2.place(relx=0.29,rely=0.31)


Label(r,text="Tamil").place(relx=0.1,rely=0.35)
m3=Entry(r)
m3.place(relx=0.29,rely=0.36)


result=Label(r,text="total:").place(relx=0.34,rely=0.55)

def ad():
    a=m1.get()
    b=m2.get()
    c=m3.get()
    
    tot=a+b+c
    Label(r,text=tot).place(0.40,rely=55)
    result.insert(0,tot)
but=Button(r,text="Login",command=lambda:ad(),width=20)
but.place(relx=0.34,rely=0.45)
r.mainloop()
        
