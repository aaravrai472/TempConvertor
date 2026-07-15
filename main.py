import tkinter as tk


def celcius_to_fahrenheit():
    try:
        celcius = float(celcius_entry.get())
        fahrenheit = (celcius * 9 / 5) + 32
        result_label.config(text=f"{celcius}°C = {fahrenheit}°F")
    except ValueError:
        result_label.config(text="Invalid Input")


def fahrenheit_to_celcius():
    try:
        fahrenheit = float(fahrenheit_entry.get())
        celcius = (fahrenheit - 32) * 5 / 9
        result_label.config(text=f"{fahrenheit}°F = {celcius}°C")
    except ValueError:
        result_label.config(text="Invalid Input")


window = tk.Tk()
window.title("Temperature Convertor")

celcius_label = tk.Label(window, text="Input Celcius:")
celcius_label.grid(row=0, column=0)

celcius_entry = tk.Entry(window)
celcius_entry.grid(row=0, column=1)

c_to_f_button = tk.Button(window, text="Convert to Fahrenheit", command=celcius_to_fahrenheit)
c_to_f_button.grid(row=0, column=2)

fahrenheit_label = tk.Label(window, text="Input Fahrenheit")
fahrenheit_label.grid(row=1, column=0)

fahrenheit_entry = tk.Entry(window)
fahrenheit_entry.grid(row=1, column=1)

f_to_c_button = tk.Button(window, text="Convert to Celcius", command=fahrenheit_to_celcius)
f_to_c_button.grid(row=1, column=2)

result_label = tk.Label(window, text="", font=("Helvetica, 14"))
result_label.grid(row=2, column=3)

window.mainloop()
