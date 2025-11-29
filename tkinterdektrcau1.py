from tkinter import *

# Tạo form đăng nhập
frmLogin = Tk()
frmLogin.title("Enter New Password")
frmLogin.geometry("320x150")
frmLogin.resizable(False, False)

# Các nhãn
lblOld = Label(frmLogin, text="Old Password:")
lblNew = Label(frmLogin, text="New Password:")
lblConfirm = Label(frmLogin, text="Enter New Password Again:")

lblOld.grid(row=0, column=0, padx=10, pady=5, sticky=E)
lblNew.grid(row=1, column=0, padx=10, pady=5, sticky=E)
lblConfirm.grid(row=2, column=0, padx=10, pady=5, sticky=E)

# Các ô nhập password
txtOld = Entry(frmLogin, show="*")
txtNew = Entry(frmLogin, show="*")
txtConfirm = Entry(frmLogin, show="*")

txtOld.grid(row=0, column=1, padx=10, pady=5)
txtNew.grid(row=1, column=1, padx=10, pady=5)
txtConfirm.grid(row=2, column=1, padx=10, pady=5)

# Hai nút OK và Cancel
btnOK = Button(frmLogin, text="OK", width=10)
btnCancel = Button(frmLogin, text="Cancel", width=10)

btnOK.grid(row=3, column=0, pady=10)
btnCancel.grid(row=3, column=1, pady=10)

frmLogin.mainloop()
