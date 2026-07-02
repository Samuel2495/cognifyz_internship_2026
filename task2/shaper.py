import tkinter as tk
from tkinter import ttk

# ==========================================
# 1 & 2. Pattern Generation Functions (Logic)
# ==========================================
def generate_pyramid(rows):
    """Generates a centered number pyramid."""
    pattern = ""
    for i in range(1, rows + 1):
        # Calculate leading spaces to center-align the text layout
        spaces = " " * (rows - i) * 2
        # Create the row string sequence
        row_nums = " ".join(str(x) for x in range(1, i + 1))
        pattern += f"{spaces}{row_nums}\n"
    return pattern

def generate_floyds_triangle(rows):
    """Generates Floyd's Triangle (continuous sequence numbers)."""
    pattern = ""
    current_num = 1
    for i in range(1, rows + 1):
        row_nums = []
        for _ in range(i):
            row_nums.append(str(current_num))
            current_num += 1
        pattern += " ".join(row_nums) + "\n"
    return pattern

def generate_inverted_triangle(rows):
    """Generates an inverted right-angled repeating number pattern."""
    pattern = ""
    for i in range(rows, 0, -1):
        row_nums = " ".join(str(i) for _ in range(i))
        pattern += row_nums + "\n"
    return pattern


# ==========================================
# 3. UI Controller Connection
# ==========================================
def on_generate_click():
    # Clear previous pattern output
    output_display.config(state="normal")
    output_display.delete("1.0", tk.END)
    
    # Retrieve user interface inputs
    selected_pattern = pattern_choice.get()
    num_rows = int(rows_slider.get())
    
    # Conditional logic to route to the correct nested loop builder
    if selected_pattern == "Centered Pyramid":
        result = generate_pyramid(num_rows)
    elif selected_pattern == "Floyd's Triangle":
        result = generate_floyds_triangle(num_rows)
    elif selected_pattern == "Inverted Grid":
        result = generate_inverted_triangle(num_rows)
    else:
        result = "Please select a valid pattern type."

    # Render pattern onto view display frame
    output_display.insert(tk.END, result)
    output_display.config(state="disabled")


# ==========================================
# 4. Creative GUI Configuration (Tkinter)
# ==========================================
root = tk.Tk()
root.title("Shaper!!")
root.geometry("520x620")
root.configure(bg="#1e1e24")  # Dark Slate theme background

# Header Title Block
title_label = tk.Label(
    root, 
    text="Shaper!!", 
    font=("Segoe UI", 16, "bold"), 
    fg="#00d2ff", 
    bg="#1e1e24"
)
title_label.pack(pady=(20, 5))

subtitle_label = tk.Label(
    root, 
    text="Task 2: Iterative Structural Number Loops", 
    font=("Segoe UI", 10), 
    fg="#a0a0aa", 
    bg="#1e1e24"
)
subtitle_label.pack(pady=(0, 20))

# Control Layout Panel Frame
control_frame = tk.Frame(root, bg="#2a2a35", bd=0, relief="flat", padx=15, pady=15)
control_frame.pack(padx=25, fill="x")

# Dropdown Input
lbl_dropdown = tk.Label(control_frame, text="Select Pattern Type:", font=("Segoe UI", 10, "bold"), fg="#ffffff", bg="#2a2a35")
lbl_dropdown.grid(row=0, column=0, sticky="w", pady=5)

pattern_choice = tk.StringVar(value="Centered Pyramid")
dropdown = ttk.Combobox(control_frame, textvariable=pattern_choice, state="readonly", width=22, font=("Segoe UI", 10))
dropdown['values'] = ("Centered Pyramid", "Floyd's Triangle", "Inverted Grid")
dropdown.grid(row=0, column=1, padx=10, pady=5)

# Slider Row Height Control Input
lbl_slider = tk.Label(control_frame, text="Number of Rows:", font=("Segoe UI", 10, "bold"), fg="#ffffff", bg="#2a2a35")
lbl_slider.grid(row=1, column=0, sticky="w", pady=10)

rows_slider = tk.Scale(
    control_frame, 
    from_=3, 
    to=12, 
    orient="horizontal", 
    bg="#2a2a35", 
    fg="#00d2ff", 
    troughcolor="#1e1e24", 
    highlightthickness=0,
    font=("Segoe UI", 9)
)
rows_slider.set(6)  # Default rows configuration initialized
rows_slider.grid(row=1, column=1, padx=10, sticky="ew")

# Custom Styled Trigger Button
btn_generate = tk.Button(
    root, 
    text="GENERATE PATTERN", 
    command=on_generate_click, 
    font=("Segoe UI", 11, "bold"), 
    bg="#00d2ff", 
    fg="#1e1e24", 
    activebackground="#00a8cc",
    activeforeground="#1e1e24",
    bd=0, 
    cursor="hand2",
    pady=8
)
btn_generate.pack(pady=20, padx=25, fill="x")

# Monospaced Output Text Viewport Display Area
output_display = tk.Text(
    root, 
    wrap="none", 
    font=("Consolas", 13, "bold"), 
    bg="#111116", 
    fg="#2ecc71",  # Matrix green color pattern matrix
    bd=0, 
    padx=15, 
    pady=15,
    height=14
)
output_display.pack(padx=25, pady=(0, 25), fill="both", expand=True)

# Start application execution loop thread
root.mainloop()