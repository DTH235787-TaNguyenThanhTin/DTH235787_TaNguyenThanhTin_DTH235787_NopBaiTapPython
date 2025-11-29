from turtle import *

t = Turtle()
t.hideturtle()
t.penup()

# Thông số ma trận
rows = 5       # số hàng
cols = 6       # số cột
spacing = 40   # khoảng cách giữa các chấm

# Tính vị trí bắt đầu để ma trận nằm giữa
start_x = -cols * spacing / 2
start_y = rows * spacing / 2

# Vẽ ma trận chấm
for i in range(rows):
    for j in range(cols):
        x = start_x + j * spacing
        y = start_y - i * spacing
        t.goto(x, y)
        t.dot(8, "black")

done()
