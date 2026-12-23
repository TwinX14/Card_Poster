import tkinter as tk


BG = "#C9ECF2"
PANEL = "#111B30"
CYAN = "#35E7E0"
DARKBLUE = "#1600D6"
PURPLE = "#B99AFF"
WHITE = "#FFFFFF"
GRAY = "#A3B4CE"

root = tk.Tk()
root.title("‌کارت‌پستال‌ساز هوشمند")
root.state("zoomed")
root.configure(bg=BG)

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=30, pady=20)

logo = tk.Label(
    header, text="کارت‌پستال‌ساز هوشمند",
    font=("0 Tabassom", 25, "bold"),
    bd=15,
    fg=DARKBLUE, bg=CYAN
)
logo.pack(side="right")

tk.mainloop()