from tkinter import Tk, Label, Entry, Button, messagebox
from datetime import date


def calculate_age():
    try:
        dob = date.fromisoformat(dob_entry.get().strip())
    except ValueError:
        messagebox.showerror("Invalid Date", "Please enter the date as YYYY-MM-DD.")
        return

    today = date.today()
    if dob > today:
        messagebox.showerror("Invalid Date", "Date of birth cannot be in the future.")
        return

    age_years = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    result_label.config(text=f"You are {age_years} years old")


root = Tk()
root.title("Age Calculator App")
root.geometry("400x400")
root.resizable(False, False)

Label(root, text="Age Calculator", font=("Arial", 16, "bold")).pack(pady=(20, 10))
Label(root, text="Enter your date of birth (YYYY-MM-DD)", font=("Arial", 11)).pack()

dob_entry = Entry(root, width=20, font=("Arial", 12))
dob_entry.pack(pady=10)

dob_entry.insert(0, "2000-01-01")

Button(root, text="Calculate Age", font=("Arial", 11), command=calculate_age).pack(pady=10)

result_label = Label(root, text="", font=("Arial", 13), fg="blue")
result_label.pack(pady=10)

root.mainloop()

