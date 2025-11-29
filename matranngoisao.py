from turtle import *

# Tạo đối tượng turtle
t = Turtle()
t.pensize(2)
t.pencolor("blue")

# Vẽ ngôi sao 5 cánh
for i in range(5):
    t.forward(150)
    t.right(144)

done()
