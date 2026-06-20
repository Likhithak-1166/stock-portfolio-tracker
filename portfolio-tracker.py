import tkinter as tk
from tkinter import ttk, messagebox

# Stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_value = 0

# Add stock function
def add_stock():
    global total_value

    stock = stock_var.get()
    qty = qty_entry.get()

    if qty == "":
        messagebox.showerror("Error", "Please enter quantity!")
        return

    try:
        qty = int(qty)
    except ValueError:
        messagebox.showerror("Error", "Quantity must be a number!")
        return

    value = stock_prices[stock] * qty
    total_value += value

    portfolio.append((stock, qty, value))

    tree.insert("", tk.END, values=(stock, qty, f"${value}"))

    total_label.config(text=f"Total Investment: ${total_value}")

    qty_entry.delete(0, tk.END)

# Save report function
def save_report():
    with open("portfolio_report.txt", "w") as file:
        file.write("===== STOCK PORTFOLIO REPORT =====\n\n")

        for stock, qty, value in portfolio:
            file.write(f"{stock} | Quantity: {qty} | Value: ${value}\n")

        file.write(f"\nTotal Investment = ${total_value}")

    messagebox.showinfo("Success", "Report saved successfully!")

# Main Window
root = tk.Tk()
root.title("Smart Stock Portfolio Tracker")
root.geometry("1000x700")
root.config(bg="#EAF4FC")

# Title
title = tk.Label(
    root,
    text="📈 Smart Stock Portfolio Tracker",
    font=("Segoe UI", 28, "bold"),
    bg="#EAF4FC",
    fg="#1E3A5F"
)
title.pack(pady=20)

# Input Frame
frame = tk.Frame(root, bg="#EAF4FC")
frame.pack(pady=20)

# Stock Symbol Label
tk.Label(
    frame,
    text="Stock Symbol",
    font=("Segoe UI", 14, "bold"),
    bg="#EAF4FC"
).grid(row=0, column=0, padx=15)

# Dropdown
stock_var = tk.StringVar()

stock_combo = ttk.Combobox(
    frame,
    textvariable=stock_var,
    values=list(stock_prices.keys()),
    state="readonly",
    font=("Segoe UI", 13),
    width=12
)
stock_combo.grid(row=0, column=1, padx=10)
stock_combo.current(0)

# Quantity Label
tk.Label(
    frame,
    text="Quantity",
    font=("Segoe UI", 14, "bold"),
    bg="#EAF4FC"
).grid(row=0, column=2, padx=15)

# Quantity Entry
qty_entry = tk.Entry(
    frame,
    font=("Segoe UI", 13),
    width=15
)
qty_entry.grid(row=0, column=3, padx=10)

# Add Button
add_btn = tk.Button(
    root,
    text="➕ Add Stock",
    command=add_stock,
    font=("Segoe UI", 13, "bold"),
    bg="#28A745",
    fg="white",
    padx=15,
    pady=8
)
add_btn.pack(pady=15)

# Table Style
style = ttk.Style()
style.theme_use("default")

style.configure(
    "Treeview",
    font=("Segoe UI", 12),
    rowheight=35
)

style.configure(
    "Treeview.Heading",
    font=("Segoe UI", 13, "bold")
)

# Portfolio Table
tree = ttk.Treeview(
    root,
    columns=("Stock", "Quantity", "Value"),
    show="headings",
    height=10
)

tree.heading("Stock", text="Stock")
tree.heading("Quantity", text="Quantity")
tree.heading("Value", text="Investment Value")

tree.column("Stock", width=200, anchor="center")
tree.column("Quantity", width=200, anchor="center")
tree.column("Value", width=250, anchor="center")

tree.pack(pady=20)

# Total Investment Label
total_label = tk.Label(
    root,
    text="Total Investment: $0",
    font=("Segoe UI", 18, "bold"),
    bg="#EAF4FC",
    fg="#D35400"
)
total_label.pack(pady=15)

# Save Button
save_btn = tk.Button(
    root,
    text="💾 Save Report",
    command=save_report,
    font=("Segoe UI", 13, "bold"),
    bg="#007BFF",
    fg="white",
    padx=15,
    pady=8
)
save_btn.pack(pady=15)

root.mainloop()