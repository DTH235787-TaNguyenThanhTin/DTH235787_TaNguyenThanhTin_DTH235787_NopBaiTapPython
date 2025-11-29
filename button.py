import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Cấu hình Style cho Button")

frame = ttk.LabelFrame(root, text="frame 2")
frame.pack(padx=10, pady=10)

reliefs = ['raised', 'sunken', 'flat', 'ridge', 'groove', 'solid']

for b in range(5):  # borderwidth từ 0 đến 4
    tk.Label(frame, text=f"borderwidth = {b}").grid(row=b, column=0, padx=5, pady=5)
    for i, relief in enumerate(reliefs):
        button = tk.Button(frame, text=relief, relief=relief, borderwidth=b, width=8)
        button.grid(row=b, column=i+1, padx=3, pady=3)

root.mainloop()
