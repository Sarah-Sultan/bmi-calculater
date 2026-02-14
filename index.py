# BMI CALCULAToR
import tkinter as tk
from unittest import result

from matplotlib import category
window = tk.Tk()
window.title("BMI Calculator")
window.geometry("400x400")

tk.Label(window, text="Enter Weight (kg)").pack()
weight_entry = tk.Entry(window)
weight_entry.pack()

tk.Label(window, text="Enter Height (m)").pack()
height_entry = tk.Entry(window)
height_entry.pack()

def calculate_bmi():
    weight = float(weight_entry.get())
    height = float(height_entry.get())

    bmi = weight / (height ** 2)

    if bmi < 18.5:
        category = "underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "overweight"
    else:
        category = "obese"

    result_label.config(text=f"BMI: {bmi:.2f}\nCategory: {category}")

tk.Button(window, text="calculate BMI", command=calculate_bmi).pack()

result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()