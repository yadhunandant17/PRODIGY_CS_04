import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
import shutil

LOG_FILE = "key_log.txt"

# ---------------- LOGIN SYSTEM ----------------
def login():
    if username.get() == "admin" and password.get() == "1234":
        login_window.destroy()
        main_app()
    else:
        messagebox.showerror("Error", "Invalid Login!")

# ---------------- SAVE INPUT ----------------
def save_input():
    user_input = entry.get()

    if user_input == "":
        messagebox.showwarning("Warning", "Input cannot be empty!")
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a") as file:
        file.write(f"[{timestamp}] {user_input}\n")

    entry.delete(0, tk.END)
    messagebox.showinfo("Saved", "Input Logged!")

# ---------------- VIEW LOGS ----------------
def view_logs():
    try:
        with open(LOG_FILE, "r") as file:
            content = file.read()

        win = tk.Toplevel(root)
        win.title("Logs")
        win.geometry("500x400")
        win.config(bg="#1e1e2f")

        text = tk.Text(win, bg="#2c2c3c", fg="white")
        text.pack(expand=True, fill="both")
        text.insert(tk.END, content)
        text.config(state="disabled")

    except:
        messagebox.showerror("Error", "No logs found!")

# ---------------- EXPORT LOGS ----------------
def export_logs():
    try:
        file_path = filedialog.asksaveasfilename(defaultextension=".txt")
        if file_path:
            shutil.copy(LOG_FILE, file_path)
            messagebox.showinfo("Exported", "Logs exported successfully!")
    except:
        messagebox.showerror("Error", "No logs to export!")

# ---------------- TOGGLE PASSWORD ----------------
def toggle_password():
    if entry.cget("show") == "*":
        entry.config(show="")
    else:
        entry.config(show="*")

# ---------------- MAIN APP ----------------
def main_app():
    global root, entry

    root = tk.Tk()
    root.title("Mini Key Logger Tool")
    root.geometry("400x350")
    root.config(bg="#1e1e2f")

    # Title
    tk.Label(root, text="Key Logger Tool",
             font=("Arial", 18, "bold"),
             bg="#1e1e2f", fg="white").pack(pady=10)

    # Entry
    entry = tk.Entry(root, width=30, show="*", font=("Arial", 12))
    entry.pack(pady=10)

    # Buttons
    btn_style = {"width": 20, "font": ("Arial", 10, "bold")}

    tk.Button(root, text="Show / Hide", command=toggle_password,
              bg="#555", fg="white", **btn_style).pack(pady=5)

    tk.Button(root, text="Save Input", command=save_input,
              bg="#4CAF50", fg="white", **btn_style).pack(pady=5)

    tk.Button(root, text="View Logs", command=view_logs,
              bg="#2196F3", fg="white", **btn_style).pack(pady=5)

    tk.Button(root, text="Export Logs", command=export_logs,
              bg="#9C27B0", fg="white", **btn_style).pack(pady=5)

    tk.Button(root, text="Exit", command=root.quit,
              bg="#f44336", fg="white", **btn_style).pack(pady=10)

    root.mainloop()

# ---------------- LOGIN WINDOW ----------------
login_window = tk.Tk()
login_window.title("Login")
login_window.geometry("300x250")
login_window.config(bg="#1e1e2f")

tk.Label(login_window, text="Login",
         font=("Arial", 16, "bold"),
         bg="#1e1e2f", fg="white").pack(pady=10)

username = tk.Entry(login_window)
username.pack(pady=5)
username.insert(0, "admin")

password = tk.Entry(login_window, show="*")
password.pack(pady=5)
password.insert(0, "1234")

tk.Button(login_window, text="Login",
          command=login,
          bg="#4CAF50", fg="white").pack(pady=10)

login_window.mainloop()