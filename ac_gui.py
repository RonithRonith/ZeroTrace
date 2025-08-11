import tkinter as tk
from tkinter import filedialog, messagebox
from email_alert import send_email
from secure_delete import secure_delete
import os
import shutil

from crypto_utils import encrypt_file, decrypt_file

selected_file = None
attempts = 0

def choose_file():
    global selected_file
    path = filedialog.askopenfilename()
    if path:
        selected_file = path
        file_label.config(text=os.path.basename(path))

def do_encrypt():
    global selected_file
    if not selected_file or not pw_entry.get():
        messagebox.showerror("Error", "Please select a file and enter a password.")
        return
    try:
        encrypt_file(selected_file, pw_entry.get())
        messagebox.showinfo("Success", "File encrypted and original deleted.")
        selected_file = None
        file_label.config(text="No file selected")
    except Exception as e:
        messagebox.showerror("Encryption Failed", str(e))

def do_decrypt():
    global attempts, selected_file
    if not selected_file or not pw_entry.get():
        messagebox.showerror("Error", "Please select a file and enter a password.")
        return
    try:
        decrypt_file(selected_file, pw_entry.get())
        messagebox.showinfo("Success", "File decrypted and encrypted copy deleted.")
        selected_file = None
        file_label.config(text="No file selected")
        attempts = 0
    except Exception as e:
        attempts += 1
        if attempts >= 3:
            try:
                send_email(selected_file)
                secure_delete(selected_file)
                messagebox.showerror("Access Blocked", "3 failed attempts. File deleted and emailed.")
            except Exception as err:
                messagebox.showerror("Error", f" Failed to send/delete: {err}")
            attempts = 0
        else:
            messagebox.showwarning("Incorrect", f"Wrong password. {3 - attempts} attempt(s) left.")



root = tk.Tk()
root.title("Zero Trace - AC Project")

tk.Label(root, text="Select a file:").pack(pady=5)
tk.Button(root, text="Browse File", command=choose_file).pack()
file_label = tk.Label(root, text="No file selected")
file_label.pack(pady=5)

tk.Label(root, text="Enter password:").pack(pady=5)
pw_entry = tk.Entry(root, show="*")
pw_entry.pack()

tk.Button(root, text="Encrypt File", command=do_encrypt).pack(pady=10)
tk.Button(root, text="Decrypt File", command=do_decrypt).pack()

root.mainloop()
