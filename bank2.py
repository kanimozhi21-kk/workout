import tkinter as tk
from tkinter import messagebox
from tkinter import font

def home():
    root=tk.Tk()
    root.title("bank")
    root.geometry("400x300")
    root.configure(bg="chocolate2")
    frame=tk.Frame(root,bg="yellow",height=20,width=1600).pack()

    label_welcome=tk.Label(root,text="welcome to our bank",font=("new times roam",16),fg="blue",bg="wheat3")
    label_welcome.pack(pady=20)

    mer_login=tk.Button(root,text="Cust login",command=customer_login,width=20)
    mer_login.config(bg="red")
    mer_login.pack(pady=10)
    ster=tk.Button(root,text="Cust login",command=register,width=20)
    ster.pack(pady=20)
    admin_log=tk.Button(root,text="Cust login",command=admin_login,width=20)
    admin_log.pack(pady=30)

    frame1=tk.Frame(root,bg="yellow",height=30,width=1600).place(rely=0.97)
    ddd=tk.Label(frame1,text="@copyright.com",font=("new times roam",16),bg="yellow",fg="black").place(relx=0.45,rely=0.97)
    
    root.mainloop()
def customer_login():      
    login=tk.Toplevel()
    login.title("Customer Login")
    login.geometry("400x300")
    login.configure(bg="chocolate2")
    
    r=tk.Frame(login,bg="blue",height=300,width=700).place(relx=0.1,rely=0.12)
    
    font_11=font.Font(weight="bold",family="Times new roman",size=30)
    tk.Label(login,text="Customer Id:",font=font_11,bg="yellow").place(relx=0.1,rely=0.15)
    #font_12=font.Font(weight="bold",family="Times new roman",size=30)
    entry_customerid=tk.Entry(login,width=20,font='arial 18')
    entry_customerid.place(relx=0.3,rely=0.17)
    
    font_12=font.Font(weight="bold",family="Times new roman",size=30)
    tk.Label(login,text="Password:",font=font_12).place(relx=0.1,rely=0.30)
    entry_password=tk.Entry(login,width=20,font='arial 18',fg="thistle")
    entry_password.config(bg="red")
    entry_password.place(relx=0.3,rely=0.32)

    def show_p():
        if entry_Password.cget('show')=="*":
            entry_pas.config(show='*')
            show_pas_var=tk.BooleanVar()
            show_pas_checkbox=tk.Checkbutton(login,text="show password",variable=show_pas_var,command=show_p)
            show_pas_checkbox.place(0.3,rely=0.42)
                               

    def nn_cus():
    
        customerid=entry_customerid.get()
        password=entry_password.get()
        if customerid and password:
            messagebox.showinfo("login successfully","welcome to Our Bank")
        else:
            messagebox.showerror("Input error","Please  enter both Customer ID and password")

    login_button=tk.Button(login,text="Login",command=nn_cus,width=20)
    login_button.config(bg="blue",activebackground="green")
    login_button.pack(pady=20)

def register():
    par=tk.Toplevel()
    par.title("Customer register")
    par.geometry("400x300")
    par.configure(bg="chocolate2")
    frame=tk.Frame(par,bg="yellow",height=30,width=1600).pack()
    
    tk.Label(par,text="NAME:").pack()
    entry_name1=tk.Entry(par)
    entry_name1.pack()

    tk.Label(par,text="DOB:").pack()
    entry_dob1=tk.Entry(par)
    entry_dob1.pack()

    tk.Label(par,text="PLACE:").pack()
    entry_place1=tk.Entry(par)
    entry_place1.pack()

    tk.Label(par,text="PHONE_NO:").pack()
    entry_no=tk.Entry(par)
    entry_no.pack()

    def rr():
        
        name=entry_name1.get()
        dob=entry_dob1.get()
        place=entry_place1.get()
        phone=entry_no.get()
        if name and dob and place and phone:
            messagebox.showinfo("login successfully","welcome to Our Bank")
        else:
            messagebox.showerror("Input error","Please  enter both Customer ID and password")

    login_button=tk.Button(par,text="REGISTER",command=rr).pack(pady=20)
    
def admin_login():
    
    parent=tk.Toplevel()
    parent.title("admin Login")
    parent.geometry("400x300")
    parent.configure(bg="chocolate2")
    
    tk.Label(parent,text="Customer Id:").pack(pady=10)
    entry_admin=tk.Entry(parent)
    entry_admin.pack(pady=10)

    tk.Label(parent,text="Password:").pack(pady=20)
    entry_password=tk.Entry(parent,show="*")
    entry_password.pack(pady=20)

    def add():
        admin=entry_admin.get()
        password=entry_password.get()
        if admin and password:
            messagebox.showinfo("login successfully","welcome to Our Bank")
        else:
            messagebox.showerror("Input error","Please  enter both Customer ID and password")

    admin_button=tk.Button(parent,text="ADMIN",command=add)
    admin_button.pack(pady=30)

home()

