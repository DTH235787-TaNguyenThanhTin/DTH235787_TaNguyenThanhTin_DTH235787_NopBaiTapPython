import tkinter as tk
from tkinter import messagebox

# Hàm tính BMI
def tinh_bmi():
    try:
        cao = float(entry_cao.get())
        nang = float(entry_nang.get())
        if cao <= 0 or nang <= 0:
            raise ValueError

        bmi = nang / (cao ** 2)
        entry_bmi.delete(0, tk.END)
        entry_bmi.insert(0, f"{bmi:.2f}")

        # Xác định tình trạng
        if bmi < 18.5:
            tinh_trang = "Gầy"
            nguy_co = "Thấp"
        elif 18.5 <= bmi <= 24.9:
            tinh_trang = "Bình thường"
            nguy_co = "Trung bình"
        elif 25 <= bmi <= 29.9:
            tinh_trang = "Hơi béo"
            nguy_co = "Hơi cao"
        else:
            tinh_trang = "Béo phì"
            nguy_co = "Rất cao"

        entry_tinhtrang.delete(0, tk.END)
        entry_tinhtrang.insert(0, tinh_trang)

        entry_nguyco.delete(0, tk.END)
        entry_nguyco.insert(0, nguy_co)

    except ValueError:
        messagebox.showerror("Lỗi", "Vui lòng nhập số hợp lệ cho chiều cao và cân nặng!")

# Thoát chương trình
def thoat():
    window.destroy()

# Tạo cửa sổ
window = tk.Tk()
window.title("Phần mềm tính BMI")
window.configure(bg="white")

# Khung màu vàng
frame = tk.Frame(window, bg="yellow", bd=2, relief="solid", padx=30, pady=20)
frame.pack(pady=30)

# Nhập chiều cao
tk.Label(frame, text="Nhập chiều cao:", bg="yellow", font=("Arial", 12)).grid(row=0, column=0, pady=5, sticky="w")
entry_cao = tk.Entry(frame, width=10, fg="red", justify="center", font=("Arial", 12, "bold"))
entry_cao.insert(0, "1.8")
entry_cao.grid(row=0, column=1, pady=5)

# Nhập cân nặng
tk.Label(frame, text="Nhập cân nặng:", bg="yellow", font=("Arial", 12)).grid(row=1, column=0, pady=5, sticky="w")
entry_nang = tk.Entry(frame, width=10, fg="red", justify="center", font=("Arial", 12, "bold"))
entry_nang.insert(0, "72")
entry_nang.grid(row=1, column=1, pady=5)

# Nút tính BMI
btn_tinh = tk.Button(frame, text="Tính BMI", bg="#4682B4", fg="white", font=("Arial", 10, "bold"), command=tinh_bmi)
btn_tinh.grid(row=2, column=0, columnspan=2, pady=10)

# Kết quả BMI
tk.Label(frame, text="BMI của bạn:", bg="yellow", font=("Arial", 12)).grid(row=3, column=0, pady=5, sticky="w")
entry_bmi = tk.Entry(frame, width=10, justify="center", font=("Arial", 12))
entry_bmi.grid(row=3, column=1, pady=5)

# Tình trạng
tk.Label(frame, text="Tình trạng của bạn:", bg="yellow", font=("Arial", 12)).grid(row=4, column=0, pady=5, sticky="w")
entry_tinhtrang = tk.Entry(frame, width=10, fg="red", justify="center", font=("Arial", 12))
entry_tinhtrang.grid(row=4, column=1, pady=5)

# Nguy cơ
tk.Label(frame, text="Nguy cơ phát triển bệnh:", bg="yellow", font=("Arial", 12)).grid(row=5, column=0, pady=5, sticky="w")
entry_nguyco = tk.Entry(frame, width=10, fg="red", justify="center", font=("Arial", 12))
entry_nguyco.grid(row=5, column=1, pady=5)

# Nút thoát
btn_thoat = tk.Button(frame, text="Thoát", bg="#4682B4", fg="white", font=("Arial", 10, "bold"), command=thoat)
btn_thoat.grid(row=6, column=0, columnspan=2, pady=10)

window.mainloop()
