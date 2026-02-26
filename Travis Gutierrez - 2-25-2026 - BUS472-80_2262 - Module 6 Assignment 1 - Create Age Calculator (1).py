# Travis Gutierrez - 2/25/2026 - BUS472-80_2262 - Module 6 Assignment 1 - Create Age Calculator
from tkinter import *
from datetime import datetime

root = Tk()
root.title("Age Calculator")
root.geometry("400x200")

name_var = StringVar()
year_var = StringVar()
month_var = StringVar()
day_var = StringVar()

Label(root, text="Your Name").grid(row=0, column=0, padx=10, pady=5, sticky=W)
Entry(root, textvariable=name_var).grid(row=0, column=1)

Label(root, text="Year").grid(row=1, column=0, padx=10, pady=5, sticky=W)
Entry(root, textvariable=year_var).grid(row=1, column=1)

Label(root, text="Month").grid(row=2, column=0, padx=10, pady=5, sticky=W)
Entry(root, textvariable=month_var).grid(row=2, column=1)

Label(root, text="Day").grid(row=3, column=0, padx=10, pady=5, sticky=W)
Entry(root, textvariable=day_var).grid(row=3, column=1)

result_label = Label(root, text="")
result_label.grid(row=5, column=0, columnspan=2)

error_label = Label(root, text="", fg="red")
error_label.grid(row=6, column=0, columnspan=2)

def calculate_age():
    error_label.config(text="")
    result_label.config(text="")

    name = name_var.get()
    year = year_var.get()
    month = month_var.get()
    day = day_var.get()

    if year == "" or month == "" or day == "":
        error_label.config(text="Error: Date fields cannot be empty.")
        return

    if not (year.isdigit() and month.isdigit() and day.isdigit()):
        error_label.config(text="Error: Year, Month, and Day must be numbers.")
        return

    year = int(year)
    month = int(month)
    day = int(day)

    if month < 1 or month > 12:
        error_label.config(text="Error: Month must be between 1 and 12.")
        return

    if day < 1 or day > 31:
        error_label.config(text="Error: Day must be between 1 and 31.")
        return

    try:
        birthdate = datetime(year, month, day)
        today = datetime.today()
        age = (today - birthdate).days / 365.25
        result_label.config(text=f"{name} your age is {age:.2f}")
    except ValueError:
        error_label.config(text="Error: Invalid date entered.")

Button(root, text="Submit", command=calculate_age).grid(row=4, column=0, columnspan=2, pady=10)

root.mainloop()
