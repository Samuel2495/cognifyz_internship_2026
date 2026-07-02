import tkinter as tk
from tkinter import ttk

# ==========================================
# 1 & 2. Conversion Logic Processing
# ==========================================
def perform_conversion():
    """Reads input, detects direction, and calculates temperature updates."""
    # Reset messages
    error_label.config(text="")
    
    try:
        # Step 1: Accept temperature input string safely
        input_val = float(entry_temp.get())
    except ValueError:
        error_label.config(text="⚠️ Please enter a valid number!")
        result_display.config(text="-- °")
        return

    # Step 3: Check user's selected conversion direction choice
    direction = direction_choice.get()

    # Step 2: Implement logic math sequences using structured branches
    if direction == "Celsius to Fahrenheit":
        converted = (input_val * 9/5) + 32
        result_display.config(text=f"{converted:.2f} °F")
    elif direction == "Fahrenheit to Celsius":
        converted = (input_val - 32) * 5/9
        result_display.config(text=f"{converted:.2f} °C")


def on_direction_change(event=None):
    """Updates unit labels dynamically when the dropdown direction changes."""
    direction = direction_choice.get()
    if direction == "Celsius to Fahrenheit":
        input_unit_label.config(text="°C")
    else:
        input_unit_label.config(text="°F")
    # Automatically recalculate if an input is already present
    if entry_temp.get():
        perform_conversion()


# ==========================================
# 4. Creative GUI Configuration (Tkinter)
# ==========================================
root = tk.Tk()
root.title("Data Meets Intelligence - TempEngine")
root.geometry("450x420")
root.configure(bg="#1a1a24")  # Midnight-indigo theme background

# Header Title Block
title_label = tk.Label(
    root, 
    text="Where Data Meets Intelligence", 
    font=("Segoe UI", 16, "bold"), 
    fg="#00ffcc", 
    bg="#1a1a24"
)
title_label.pack(pady=(25, 5))

subtitle_label = tk.Label(
    root, 
    text="Task 4: Precision Temperature Conversion Engine", 
    font=("Segoe UI", 10), 
    fg="#8a8a9e", 
    bg="#1a1a24"
)
subtitle_label.pack(pady=(0, 20))

# Main Control Frame Card
main_card = tk.Frame(root, bg="#242433", bd=0, padx=20, pady=20)
main_card.pack(padx=30, fill="x")

# Dropdown Menu Row (Choose Conversion Direction)
lbl_dir = tk.Label(main_card, text="Select Direction:", font=("Segoe UI", 10, "bold"), fg="#ffffff", bg="#242433")
lbl_dir.grid(row=0, column=0, sticky="w", pady=5)

direction_choice = tk.StringVar(value="Celsius to Fahrenheit")
dropdown = ttk.Combobox(main_card, textvariable=direction_choice, state="readonly", width=22, font=("Segoe UI", 10))
dropdown['values'] = ("Celsius to Fahrenheit", "Fahrenheit to Celsius")
dropdown.grid(row=0, column=1, padx=10, pady=5, columnspan=2)
dropdown.bind("<<ComboboxSelected>>", on_direction_change)

# Input Row
lbl_input = tk.Label(main_card, text="Enter Value:", font=("Segoe UI", 10, "bold"), fg="#ffffff", bg="#242433")
lbl_input.grid(row=1, column=0, sticky="w", pady=15)

entry_temp = tk.Entry(main_card, font=("Segoe UI", 12, "bold"), bg="#1a1a24", fg="#ffffff", bd=0, insertbackground="white", width=12, justify="center")
entry_temp.grid(row=1, column=1, padx=(10, 2), pady=15, sticky="w")
entry_temp.bind("<KeyRelease>", lambda event: perform_conversion()) # Real-time conversion update on type

input_unit_label = tk.Label(main_card, text="°C", font=("Segoe UI", 11, "bold"), fg="#00ffcc", bg="#242433")
input_unit_label.grid(row=1, column=2, sticky="w", pady=15)

# Error Message Row area
error_label = tk.Label(root, text="", font=("Segoe UI", 9, "bold"), fg="#ff3366", bg="#1a1a24")
error_label.pack(pady=(10, 0))

# Output Section Frame Display Panel
output_panel = tk.Frame(root, bg="#11111a", pady=15)
output_panel.pack(fill="x", padx=30, pady=15)

lbl_res_title = tk.Label(output_panel, text="CONVERTED OUTPUT", font=("Segoe UI", 8, "bold"), fg="#8a8a9e", bg="#11111a")
lbl_res_title.pack()

result_display = tk.Label(output_panel, text="-- °", font=("Consolas", 24, "bold"), fg="#00ffcc", bg="#11111a")
result_display.pack(pady=5)

# Trigger initialization step explicitly
on_direction_change()

# Start application thread window loop
root.mainloop()