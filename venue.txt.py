import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import sqlite3
import webbrowser

# Database setup
conn = sqlite3.connect("books_database.db")
cursor = conn.cursor()

# Create the books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT NOT NULL,
    pdf_path TEXT NOT NULL
)
""")
conn.commit()

# Function to upload a PDF
def upload_pdf():
    file_path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
    if file_path:
        pdf_path_var.set(file_path)
        messagebox.showinfo("PDF Upload", f"PDF uploaded: {file_path}")
    else:
        messagebox.showerror("PDF Upload", "No PDF selected!")

# Function to save book details
def save_book():
    subject = subject_entry.get()
    pdf_path = pdf_path_var.get()

    if subject and pdf_path:
        cursor.execute("INSERT INTO books (subject, pdf_path) VALUES (?, ?)", (subject, pdf_path))
        conn.commit()
        messagebox.showinfo("Success", "Book details saved successfully!")
        subject_entry.delete(0, tk.END)
        pdf_path_var.set("")
        refresh_table()
    else:
        messagebox.showerror("Error", "Please provide a subject and upload a PDF!")

# Function to refresh the table
def refresh_table():
    for item in book_table.get_children():
        book_table.delete(item)
    cursor.execute("SELECT * FROM books")
    for row in cursor.fetchall():
        book_table.insert("", "end", values=row)

# Function to view the selected PDF
def view_pdf():
    selected_item = book_table.selection()
    if not selected_item:
        messagebox.showerror("Error", "No book selected!")
        return
    book = book_table.item(selected_item, "values")
    pdf_path = book[2]
    try:
        webbrowser.open(pdf_path)
    except Exception as e:
        messagebox.showerror("Error", f"Could not open PDF: {e}")

# Function to delete the selected book
def delete_book():
    selected_item = book_table.selection()
    if not selected_item:
        messagebox.showerror("Error", "No book selected!")
        return
    book = book_table.item(selected_item, "values")
    book_id = book[0]
    cursor.execute("DELETE FROM books WHERE book_id = ?", (book_id,))
    conn.commit()
    refresh_table()
    messagebox.showinfo("Success", "Book deleted successfully!")

# Function to navigate back to the admin page
def back_to_admin():
    book_frame.pack_forget()
    admin_frame.pack(fill="both", expand=True)

# Book database frame
book_frame = tk.Frame()

# Labels and entries
tk.Label(book_frame, text="Subject").pack(pady=5)
subject_entry = tk.Entry(book_frame)
subject_entry.pack(pady=5)

tk.Label(book_frame, text="PDF File").pack(pady=5)
pdf_path_var = tk.StringVar()
tk.Button(book_frame, text="Upload PDF", command=upload_pdf).pack(pady=5)

# Buttons
tk.Button(book_frame, text="Save Book", command=save_book).pack(pady=5)

# Book table
book_table = ttk.Treeview(book_frame, columns=("Book ID", "Subject", "PDF Path"), show="headings")
book_table.heading("Book ID", text="Book ID")
book_table.heading("Subject", text="Subject")
book_table.heading("PDF Path", text="PDF Path")
book_table.column("Book ID", width=100)
book_table.column("Subject", width=200)
book_table.column("PDF Path", width=300)
book_table.pack(pady=10, fill="both", expand=True)

# Action buttons
tk.Button(book_frame, text="View PDF", command=view_pdf).pack(pady=5)
tk.Button(book_frame, text="Delete Book", command=delete_book).pack(pady=5)
tk.Button(book_frame, text="Back", command=back_to_admin).pack(pady=5)

# Admin frame
admin_frame = tk.Frame()
tk.Label(admin_frame, text="Admin Page", font=("Arial", 20)).pack(pady=20)
tk.Button(admin_frame, text="Open Book Database", command=lambda: [admin_frame.pack_forget(), book_frame.pack(fill="both", expand=True)]).pack(pady=10)

# Application setup
admin_frame.pack(fill="both", expand=True)
# Refresh table on loading book frame
book_frame.bind("<Visibility>", lambda event: refresh_table())

# Start the application

conn.close()
