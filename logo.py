'''from turtle import *
import turtle
from tkinter import *
from PIL import ImageTk,Image
def logo():
    
    hideturtle()
    pensize(2)
    pencolor("gold")
    speed(15)
    penup()
    setpos(100,150)
    pendown()
    lt(90)
    circle(70,180)

    pensize(2)
    pencolor("gold")
    speed(15)
    penup()
    setpos(-40,120)
    pendown()
    lt(360)
    circle(70,180)

    pensize(5)
    pencolor("gold")
    speed(15)
    penup()
    setpos(-60,120)
    pendown()
    lt(180)
    circle(90,180)

    pensize(5)
    pencolor("gold")
    speed(15)
    penup()
    setpos(120,150)
    pendown()
    lt(360)
    circle(90,180)
    
    tracer(20)
    pensize(5)
    pencolor("black")
    speed(20)
    penup()
    setpos(-15,82)
    pendown()
    lt(90)
    fd(90)
    lt(80)
    fd(70)

    pensize(4)
    pencolor("black")
    speed(20)
    penup()
    setpos(89,153)
    pendown()
    lt(400)
    circle(15,150)
    lt(5)
    fd(20)
    lt(10)
    bk(30)
    lt(200)
    circle(30,150)
    lt(5)
    fd(20)
    lt(10)
    bk(30)
    lt(200)
    circle(15,150)
    rt(-10)
    fd(53)

    pensize(3)
    pencolor("black")
    speed(20)
    penup()
    setpos(57,145)
    pendown()
    begin_fill()
    color("black")
    lt(150)
    fd(50)
    lt(90)
    fd(10)
    lt(90)
    fd(40)
    end_fill()

    pensize(3)
    pencolor("black")
    speed(20)
    penup()
    setpos(8,145)
    pendown()
    begin_fill()
    color("black")
    lt(200)
    fd(40)
    lt(90)
    fd(10)
    lt(90)
    fd(55)
    end_fill()

    penup()
    setpos(17,100)
    pendown()
    pencolor("brown")
    write("K2",font=("verdana",20,"bold"))

    pensize(3)
    pencolor("dark green")
    speed(20)
    penup()
    setpos(110,130)
    pendown()
    begin_fill()
    color("dark green")
    lt(90)
    circle(5)
    end_fill()

    pensize(3)
    pencolor("dark green")
    speed(20)
    penup()
    setpos(-50,130)
    pendown()
    begin_fill()
    color("dark green")
    lt(90)
    circle(5)
    end_fill()
    ontimer(bye,1000)
logo()
done()

def main_page():
    
    np=Tk()
    np.title("restrandant")
    #frame=Frame(np,width=20)
    #frame.pack()
    
    img=ImageTk.PhotoImage(Image.open("photo.jpg"))
    label=Label(image=img).pack()
    
    Label(np,text="main_page").pack(pady=20)
    frame=Frame(np,bg="black",height=30,width=1600).place(rely=0.00)
    label=Button(np,text="HOME",command=main_page,bg="black",fg="white",height=1).place(relx=0.02,rely=0.00)
    menu_but=Button(np,text="MENU",command=menu,bg="black",fg="white",height=1).place(relx=0.06,rely=0.00)
    about_but=Button(np,text="ABOUT",command=about,bg="black",fg="white",height=1).place(relx=0.1,rely=0.00)
    con_but=Button(np,text="CONTACT",command=about,bg="black",fg="white",height=1).place(relx=0.14,rely=0.00)
    
    np.mainloop()
def menu():
    parent=Tk()
    parent.title("admin Login")
    parent.geometry("400x300")
    parent.configure(bg="chocolate2") 
def about():
    parent=Tk()
    parent.title("admin Login")
    parent.geometry("400x300")
    parent.configure(bg="chocolate2")
def contact():
    parent=Tk()
    parent.title("admin Login")
    parent.geometry("400x300")
    parent.configure(bg="chocolate2")


main_page()

'''   
import tkinter as tk
from tkinter import ttk
app=tk.Tk()
app.title("tabbed")

notebook=ttk.Notebook(app)
login_frame=ttk.Frame(notebook)
notebook.add(login_frame,text="Home")
PREDEFINED_USERNAME = "admin"
PREDEFINED_PASSWORD = "password"

# Function to handle login
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == PREDEFINED_USERNAME and password == PREDEFINED_PASSWORD:
        messagebox.showinfo("Login", "Login Successful!")
        show_registration_page()
    else:
        messagebox.showerror("Login", "Invalid Username or Password!")

# Function to switch to the registration page
def show_registration_page():
    login_frame=Frame.pack_forget()
    registration_frame.pack(fill="both", expand=True)


# Function to handle registration
def register():
    full_name = full_name_entry.get()
    email = email_entry.get()
    gender = gender_combobox.get()
    password = reg_password_entry.get()

    if full_name and email and gender != "Select Gender" and password:
        messagebox.showinfo("Register", "Registration Successful!")
        show_image_page()
    else:
        messagebox.showerror("Register", "Please fill all fields!")


# Function to show the page with an image
def show_image_page():
    registration_frame.pack_forget()
    image_frame.pack(fill="both", expand=True)

# Create the main application window
app = tk.Tk()
app.title("Login and Registration")
app.geometry("400x400")


# Login Page
login_frame = ttk.Frame(app)
login_frame.pack(fill="both", expand=True)

ttk.Label(login_frame, text="Login", font=("Arial", 20)).pack(pady=20)


ttk.Label(login_frame, text="Username").pack()
username_entry = ttk.Entry(login_frame)
username_entry.pack()

ttk.Label(login_frame, text="Password").pack()
password_entry = ttk.Entry(login_frame, show="*")
password_entry.pack()

ttk.Button(login_frame, text="Login", command=login).pack(pady=10)

# Registration Page
registration_frame = ttk.Frame(app)

PREDEFINED_USERNAME = "admin"
PREDEFINED_PASSWORD = "password"

# Function to handle login
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == PREDEFINED_USERNAME and password == PREDEFINED_PASSWORD:
        messagebox.showinfo("Login", "Login Successful!")
        show_registration_page()
    else:
        messagebox.showerror("Login", "Invalid Username or Password!")

# Function to switch to the registration page
def show_registration_page():
    notebook=ttk.Notebook(app)
    login_frame=ttk.Frame(notebook).pack_forget()
    notebook.add(login_frame,text="admin")
    registration_frame.pack(fill="both", expand=True)


# Function to handle registration
def register():
    full_name = full_name_entry.get()
    email = email_entry.get()
    gender = gender_combobox.get()
    password = reg_password_entry.get()

    if full_name and email and gender != "Select Gender" and password:
        messagebox.showinfo("Register", "Registration Successful!")
        show_image_page()
    else:
        messagebox.showerror("Register", "Please fill all fields!")

# Function to show the page with an image
def show_image_page():
    registration_frame.pack_forget()
    image_frame.pack(fill="both", expand=True)

# Login Page
login_frame = ttk.Frame(app)
login_frame.pack(fill="both", expand=True)


ttk.Label(login_frame, text="Login", font=("Arial", 20)).pack(pady=20)


ttk.Label(login_frame, text="Username").pack()
username_entry = ttk.Entry(login_frame)
username_entry.pack()

ttk.Label(login_frame, text="Password").pack()
password_entry = ttk.Entry(login_frame, show="*")
password_entry.pack()

ttk.Button(login_frame, text="Login", command=login).pack(pady=10)


ab_frame=ttk.Frame(notebook)
notebook.add(ab_frame,text="About")

label1=ttk.Label(ab_frame,text="about",font=("Arial",14)).pack(pady=30)
notebook.pack(expand=True,fill="both")

app.mainloop()
'''import tkinter as tk
from tkinter import messagebox
from tkinter.ttk import Combobox
from PIL import ImageTk,Image

# Predefined username and password
PREDEFINED_USERNAME = "admin"
PREDEFINED_PASSWORD = "password"

# Function to handle login
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == PREDEFINED_USERNAME and password == PREDEFINED_PASSWORD:
        messagebox.showinfo("Login", "Login Successful!")
        show_registration_page()
    else:
        messagebox.showerror("Login", "Invalid Username or Password!")

# Function to switch to the registration page
def show_registration_page():
    login_frame.pack_forget()
    registration_frame.pack(fill="both", expand=True)

# Function to handle registration
def register():
    full_name = full_name_entry.get()
    email = email_entry.get()
    gender = gender_combobox.get()
    password = reg_password_entry.get()

    if full_name and email and gender != "Select Gender" and password:
        messagebox.showinfo("Register", "Registration Successful!")
        show_image_page()
    else:
        messagebox.showerror("Register", "Please fill all fields!")

# Function to show the page with an image
def show_image_page():
    registration_frame.pack_forget()
    image_frame.pack(fill="both", expand=True)

# Create the main application window
app = tk.Tk()
app.title("Login and Registration")
app.geometry("400x400")


# Login Page
login_frame = tk.Frame(app)
login_frame.pack(fill="both", expand=True)

login_img = Image.open("photo1.jpg")  # Replace with your image path
login_img = login_img.resize((100, 100))
login_photo = ImageTk.PhotoImage(login_img)
tk.Label(login_frame, image=login_photo).pack(pady=10)


tk.Label(login_frame, text="Login", font=("Arial", 20)).pack(pady=20)

frame=tk.Frame(login_frame,bg="black",height=30,width=1600).place(rely=0.00)
label=tk.Label(login_frame,text="HOME",bg="black",fg="white",height=1).place(relx=0.02,rely=0.00)
menu_but=tk.Label(login_frame,text="MENU",bg="black",fg="white",height=1).place(relx=0.06,rely=0.00)
about_but=tk.Label(login_frame,text="ABOUT",bg="black",fg="white",height=1).place(relx=0.1,rely=0.00)
con_but=tk.Label(login_frame,text="CONTACT",bg="black",fg="white",height=1).place(relx=0.14,rely=0.00)


tk.Label(login_frame, text="Username").pack()
username_entry = tk.Entry(login_frame)
username_entry.pack()

tk.Label(login_frame, text="Password").pack()
password_entry = tk.Entry(login_frame, show="*")
password_entry.pack()

tk.Button(login_frame, text="Login", command=login).pack(pady=10)

# Registration Page
registration_frame = tk.Frame(app)

tk.Label(registration_frame, text="Registration", font=("Arial", 20)).pack(pady=20)

tk.Label(registration_frame, text="Full Name").pack()
full_name_entry = tk.Entry(registration_frame)
full_name_entry.pack()

tk.Label(registration_frame, text="Email").pack()
email_entry = tk.Entry(registration_frame)
email_entry.pack()

tk.Label(registration_frame, text="Gender").pack()
gender_combobox = Combobox(registration_frame, values=["Male", "Female", "Other"])
gender_combobox.pack()
gender_combobox.set("Select Gender")

tk.Label(registration_frame, text="Password").pack()
reg_password_entry = tk.Entry(registration_frame, show="*")
reg_password_entry.pack()

tk.Button(registration_frame, text="Register", command=register).pack(pady=10)

# Image Page
image_frame = tk.Frame(app)

tk.Label(image_frame, text="Welcome!", font=("Arial", 20)).pack(pady=20)

#img=Image.PhotoImage(Image.open("photo1.jpg"))
#label=Label(image=img).pack()

# Load and display an image

img = Image.open("photo1.jpg")  # Replace with your image path
img = img.resize((200, 200))
photo = ImageTk.PhotoImage(img)
tk.Label(image_frame, image=photo).pack(pady=10)

# Start the application
app.mainloop()'''

                     




    




