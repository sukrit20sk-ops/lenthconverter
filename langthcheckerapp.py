import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        value = float(entry_value.get())
        unit = unit_selection.get()
        
        if unit == "CM to Inches":
            result = value / 2.54
            lbl_result.config(text=f"{value} cm = {result:.2f} inches", fg="#2E7D32")
        else:
            result = value * 2.54
            lbl_result.config(text=f"{value} inches = {result:.2f} cm", fg="#1565C0")
            
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number to convert.")

root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")
root.configure(bg="#fdfdfd")

header = tk.Label(root, text="📏 Length Converter", font=("Arial", 18, "bold"), bg="#fdfdfd", fg="#333")
header.pack(pady=20)

frame = tk.Frame(root, bg="#fdfdfd")
frame.pack(pady=10)

tk.Label(frame, text="Enter Value:", bg="#fdfdfd", font=("Arial", 10)).grid(row=0, column=0, padx=10, pady=10)
entry_value = tk.Entry(frame, font=("Arial", 12), width=10, bd=2, relief="groove")
entry_value.grid(row=0, column=1, pady=10)

unit_selection = tk.StringVar(root)
unit_selection.set("CM to Inches")
dropdown = tk.OptionMenu(frame, unit_selection, "CM to Inches", "Inches to CM")
dropdown.config(width=12, bg="#eeeeee")
dropdown.grid(row=1, column=0, columnspan=2, pady=10)

convert_btn = tk.Button(root, text="Convert", command=convert, bg="#333333", fg="white", 
                        font=("Arial", 11, "bold"), width=15, cursor="hand2")
convert_btn.pack(pady=20)

lbl_result = tk.Label(root, text="Result will appear here", font=("Arial", 12, "italic"), bg="#fdfdfd", fg="gray")
lbl_result.pack(pady=10)

footer = tk.Label(root, text="Quick & Accurate Conversions", font=("Arial", 8), bg="#fdfdfd", fg="#bbb")
footer.pack(side="bottom", pady=10)

root.mainloop()