'''import tkinter as tk
from tkinter import messagebox
from tkinter.ttk import Combobox, Notebook
from PIL import Image, ImageTk  # For displaying images

# Predefined username and password
PREDEFINED_USERNAME = "admin"
PREDEFINED_PASSWORD = "password"

# Function to handle login
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == PREDEFINED_USERNAME and password == PREDEFINED_PASSWORD:
        messagebox.showinfo("Login", "Login Successful!")
        notebook.select(1)  # Switch to the Registration tab
    else:
        messagebox.showerror("Login", "Invalid Username or Password!")

# Function to handle registration
def register():
    full_name = full_name_entry.get()
    email = email_entry.get()
    gender = gender_combobox.get()
    password = reg_password_entry.get()

    if full_name and email and gender != "Select Gender" and password:
        messagebox.showinfo("Register", "Registration Successful!")
        notebook.select(2)  # Switch to the Welcome tab
    else:
        messagebox.showerror("Register", "Please fill all fields!")

# Create the main application window
app = tk.Tk()
app.title("Tabbed Interface: Login & Registration")
app.geometry("400x400")

# Notebook (tabbed interface)
notebook = Notebook(app)
notebook.pack(fill="both", expand=True)

# Login Tab
login_tab = tk.Frame(notebook)
notebook.add(login_tab, text="Login")

# Load and display an image on the login page
try:
    login_img = Image.open("login_image.jpg")  # Replace with your image path
    login_img = login_img.resize((100, 100), Image.ANTIALIAS)
    login_photo = ImageTk.PhotoImage(login_img)
    tk.Label(login_tab, image=login_photo).pack(pady=10)
except FileNotFoundError:
    tk.Label(login_tab, text="Login Image not found.").pack(pady=10)

tk.Label(login_tab, text="Login", font=("Arial", 20)).pack(pady=10)

tk.Label(login_tab, text="Username").pack()
username_entry = tk.Entry(login_tab)
username_entry.pack()

tk.Label(login_tab, text="Password").pack()
password_entry = tk.Entry(login_tab, show="*")
password_entry.pack()

tk.Button(login_tab, text="Login", command=login).pack(pady=10)

# Registration Tab
registration_tab = tk.Frame(notebook)
notebook.add(registration_tab, text="Register")

tk.Label(registration_tab, text="Registration", font=("Arial", 20)).pack(pady=20)

tk.Label(registration_tab, text="Full Name").pack()
full_name_entry = tk.Entry(registration_tab)
full_name_entry.pack()

tk.Label(registration_tab, text="Email").pack()
email_entry = tk.Entry(registration_tab)
email_entry.pack()

tk.Label(registration_tab, text="Gender").pack()
gender_combobox = Combobox(registration_tab, values=["Male", "Female", "Other"])
gender_combobox.pack()
gender_combobox.set("Select Gender")

tk.Label(registration_tab, text="Password").pack()
reg_password_entry = tk.Entry(registration_tab, show="*")
reg_password_entry.pack()

tk.Button(registration_tab, text="Register", command=register).pack(pady=10)

# Welcome Tab
welcome_tab = tk.Frame(notebook)
notebook.add(welcome_tab, text="Welcome")

tk.Label(welcome_tab, text="Welcome!", font=("Arial", 20)).pack(pady=20)

# Load and display an image on the welcome page
try:
    welcome_img = Image.open("welcome_image.jpg")  # Replace with your image path
    welcome_img = welcome_img.resize((200, 200), Image.ANTIALIAS)
    welcome_photo = ImageTk.PhotoImage(welcome_img)
    tk.Label(welcome_tab, image=welcome_photo).pack(pady=10)
except FileNotFoundError:
    tk.Label(welcome_tab, text="Welcome Image not found.").pack(pady=10)

# Start the application
app.mainloop()'''


import sqlite3
from tkinter import *
from tkinter import Entry, Label, Button, messagebox, filedialog

# Connect to the database
conn_ma = sqlite3.connect("materials.db")
cursor_ma = conn_ma.cursor()

# Create the materials table
cursor_ma.execute("""
CREATE TABLE IF NOT EXISTS materials (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT,
    material TEXT
)
""")
conn_ma.commit()

# Function to add material
def add_material():
    subject = material_subject_entry.get()
    material_path = material_entry.get()

    if subject and material_path:
        try:
            cursor_ma.execute(
                "INSERT INTO materials (subject, material) VALUES (?, ?)", 
                (subject, material_path)
            )
            conn_ma.commit()
            messagebox.showinfo("Success", "Material added successfully!")
            material_subject_entry.delete(0, END)
            material_entry.delete(0, END)
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")
    else:
        messagebox.showerror("Input Error", "Please fill all fields!")

# Function to browse for a PDF file
def browse_file():
    file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf"), ("All Files", "*.*")])
    material_entry.delete(0, END)
    material_entry.insert(0, file_path)

# Create the GUI
app = Tk()
app.title("Material Management")
app.geometry("400x300")

Label(app, text="Subject").pack(pady=5)
material_subject_entry = Entry(app)
material_subject_entry.pack(pady=5)

Label(app, text="Material (PDF Path)").pack(pady=5)
material_entry = Entry(app, width=40)
material_entry.pack(pady=5)

Button(app, text="Browse", command=browse_file).pack(pady=5)
Button(app, text="Add Material", command=add_material).pack(pady=10)

app.mainloop()

