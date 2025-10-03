
'''from tkinter import *
import tkinter as tk
from tkinter import ttk,font
from tkinter import messagebox'''

'''def customer_login(r):
    parent=Toplevel(r)
    customerid=entry_customerid.get()
    password=entry_password.get()
    if customerid and password:
        messagebox.showinfo("login successfully","welcome to Our Bank")
    else:
        messagebox.showerror("Input error","Please  enter both Customer ID and password")
parent=Tk()
parent.title("Customer Login")
parent.geometry("400x300")
    
label_customerid=Label(parent,text="Customer Id:")
label_customerid.pack()
entry_customerid=Entry(parent)
entry_customerid.pack()

label_password=Label(parent,text="Password:")
label_password.pack()
entry_password=Entry(parent,show="*")
entry_password.pack()

login_button=Button(parent,text="Login",command=customer_login)
login_button.pack()

parent.mainloop()

def register(r):
    parent=Toplevel(r)
    name=entry_name1.get()
    dob=entry_dob1.get()
    place=entry_place1.get()
    phone=entry_no.get()
    if name and dob and place and phone:
        messagebox.showinfo("login successfully","welcome to Our Bank")
    else:
        messagebox.showerror("Input error","Please  enter both Customer ID and password")
   
parent=Tk()
parent.title("Customer register")
parent.geometry("400x300")
    
label_name1=Label(parent,text="NAME:")
label_name1.pack()
entry_name1=Entry(parent)
entry_name1.pack()

label_dob1=Label(parent,text="DOB:")
label_dob1.pack()
entry_dob1=Entry(parent)
entry_dob1.pack()

label_place1=Label(parent,text="PLACE:")
label_place1.pack()
entry_place1=Entry(parent)
entry_place1.pack()

label_no=Label(parent,text="PHONE_NO:")
label_no.pack()
entry_no=Entry(parent)
entry_no.pack()


login_button=Button(parent,text="REGISTER",command=register).pack()

parent.mainloop()

def admin_login():
    parent=Toplevel(r)
    admin=entry_admin.get()
    password=entry_password.get()
    if admin and password:
        messagebox.showinfo("login successfully","welcome to Our Bank")
    else:
        messagebox.showerror("Input error","Please  enter both Customer ID and password")
parent=Tk()
parent.title("admin Login")
parent.geometry("400x300")
    
label_admin=Label(parent,text="Customer Id:")
label_admin.pack()
entry_admin=Entry(parent)
entry_admin.pack()

label_password=Label(parent,text="Password:")
label_password.pack()
entry_password=Entry(parent,show="*")
entry_password.pack()

admin_button=Button(parent,text="ADMIN",command=admin_login)
admin_button.pack()

parent.mainloop()


def home():

    parent=tk.Tk()
    frame=ttk.Frame(parent)
    parent.title("BANK")
    parent.geometry("400x400")'''
    
'''a_button=Button(parent,text="CUSTOMER LOGIN",command=lambda:customer_login(r))
a.pack(pady=10)
b=Button(parent,text="CUSTOMER REGISTER",command=lambda:register(r))
b.pack(pady=10)
c=Button(parent,text="ADMIN LOGIN",command=lambda:admin_login(r))
c.pack(pady=10)'''

'''button=tk.Button(Frame,text="Increase",command=customer_login)
button.pack(padx=10,pady=10,side=tk.LEFT)
button=tk.Button(Frame,text="decrement",command=register)
button.pack(padx=10,pady=10,side=tk.LEFT)
button=tk.Button(Frame,text="display",command=admin_login)
button.pack(padx=10,pady=10,side=tk.LEFT)
Frame.pack(padx=5,pady=5)
parent.mainloop()

home()'''

'''import tkinter as tk
from tkinter import messagebox
PREDEFINED_USERNAME = "admin"
PREDEFINED_PASSWORD = "password"
def login():
    username = username_entry.get()
    password = password_entry.get()
    if username == PREDEFINED_USERNAME and password == PREDEFINED_PASSWORD:
        show_registration_page()
    else:
        messagebox.showerror("Login", "Invalid Username or Password!")
def show_registration_page():
    login_frame.pack_forget()
    registration_frame.pack(fill="both", expand=True)

app = tk.Tk()
app.title("Login and Registration")
app.geometry("400x300")

# Login Page
login_frame = tk.Frame(app)
login_frame.pack(fill="both", expand=True)
tk.Label(login_frame, text="Login", font=("Arial", 20)).pack(pady=20)
tk.Label(login_frame, text="Username").pack()
username_entry = tk.Entry(login_frame)
username_entry.pack()
tk.Label(login_frame, text="Password").pack()
password_entry = tk.Entry(login_frame, show="*")
password_entry.pack()
tk.Button(login_frame, text="Login", command=login).pack(pady=10)
registration_frame = tk.Frame(app)
tk.Label(registration_frame, text="Registration", font=("Arial", 20)).pack(pady=20)
tk.Label(registration_frame, text="Full Name").pack()
full_name_entry = tk.Entry(registration_frame)
full_name_entry.pack()
tk.Label(registration_frame, text="Email").pack()
email_entry = tk.Entry(registration_frame)
email_entry.pack()
tk.Label(registration_frame, text="Password").pack()
reg_password_entry = tk.Entry(registration_frame, show="*")
reg_password_entry.pack()
tk.Button(registration_frame, text="Register", command=lambda: messagebox.showinfo("Register", "Registration Successful!")).pack(pady=10)
app.mainloop()'''

import tkinter as tk
from tkinter import messagebox
from tkinter.ttk import Combobox,Notebook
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
        notebook.select(1)
    else:
        messagebox.showerror("Login", "Invalid Username or Password!")

# Function to switch to the registration page
'''def show_registration_page():
    login_frame=Frame.pack_forget()
    
    registration_frame.pack(fill="both", expand=True)'''


# Function to handle registration
def register():
    full_name = full_name_entry.get()
    email = email_entry.get()
    gender = gender_combobox.get()
    password = reg_password_entry.get()

    if full_name and email and gender != "Select Gender" and password:
        messagebox.showinfo("Register", "Registration Successful!")
        notebook.select(2)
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


login_img = Image.open("photo1.jpg")  # Replace with your image path
login_img = login_img.resize((100, 100))
login_photo = ImageTk.PhotoImage(login_img)
ttk.Label(login_frame, image=login_photo).pack(pady=10)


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
hhh()


'''import tkinter as tk
from tkinter import messagebox
from tkinter.ttk import Combobox
from PIL import Image, ImageTk  # For displaying the image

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

# Load and display an image on the login page
try:
    login_img = Image.open("photo1.jpg")  # Replace with your image path
    login_img = login_img.resize((100, 100))
    login_photo = ImageTk.PhotoImage(login_img)
    tk.Label(login_frame, image=login_photo).pack(pady=10)
except FileNotFoundError:
    tk.Label(login_frame, text="Login Image not found.").pack(pady=10)

tk.Label(login_frame, text="Login", font=("Arial", 20)).pack(pady=10)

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

# Load and display an image on the final page
try:
    img = Image.open("photo1.jpg")  # Replace with your image path
    img = img.resize((200, 200))
    photo = ImageTk.PhotoImage(img)
    tk.Label(image_frame, image=photo).pack(pady=10)
except FileNotFoundError:
    tk.Label(image_frame, text="Final Image not found.").pack(pady=10)

# Start the application
app.mainloop()'''
