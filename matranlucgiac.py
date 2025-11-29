from turtle import *

t = Turtle()
t.pensize(2)
t.pencolor("red")

# Vẽ hình lục giác đều (6 cạnh)
for i in range(6):
    t.forward(100)
    t.left(60)

done()
