import tkinter as tk
from tkinter import ttk, messagebox

# Conversion functions
def km_to_miles(km): return km * 0.621371
def miles_to_km(miles): return miles / 0.621371
def c_to_f(c): return (c * 9/5) + 32
def f_to_c(f): return (f - 32) * 5/9
def kg_to_pounds(kg): return kg * 2.20462
def pounds_to_kg(pounds): return pounds / 2.20462
def cm_to_inches(cm): return cm / 2.54
def inches_to_cm(inches): return inches * 2.54
def liters_to_gallons(liters): return liters * 0.264172
def gallons_to_liters(gallons): return gallons / 0.264172
def sqm_to_sqft(sqm): return sqm * 10.7639
def sqft_to_sqm(sqft): return sqft / 10.7639

# Conversion dictionary
conversions = {
    "Kilometers to Miles": km_to_miles,
    "Miles to Kilometers": miles_to_km,
    "Celsius to Fahrenheit": c_to_f,
    "Fahrenheit to Celsius": f_to_c,
    "Kilograms to Pounds": kg_to_pounds,
    "Pounds to Kilograms": pounds_to_kg,
    "Centimeters to Inches": cm_to_inches,
    "Inches to Centimeters": inches_to_cm,
    "Liters to Gallons": liters_to_gallons,
    "Gallons to Liters": gallons_to_liters,
    "Square meters to Square feet": sqm_to_sqft,
    "Square feet to Square meters": sqft_to_sqm,
}

# Function to perform conversion
def convert():
    try:
        value = float(entry_value.get())
        choice = combo.get()
        result = conversions[choice](value)
        label_result.config(text=f"Result: {result:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

# GUI setup
root = tk.Tk()
root.title("🌍 Unit Converter")
root.geometry("400x300")
root.resizable(False, False)

# Widgets
label = tk.Label(root, text="Select Conversion:", font=("Arial", 12))
label.pack(pady=10)

combo = ttk.Combobox(root, values=list(conversions.keys()), font=("Arial", 11), state="readonly")
combo.current(0)
combo.pack(pady=5)

entry_value = tk.Entry(root, font=("Arial", 12))
entry_value.pack(pady=10)

btn = tk.Button(root, text="Convert", command=convert, font=("Arial", 12), bg="lightblue")
btn.pack(pady=10)

label_result = tk.Label(root, text="Result: ", font=("Arial", 14, "bold"))
label_result.pack(pady=20)

root.mainloop()
