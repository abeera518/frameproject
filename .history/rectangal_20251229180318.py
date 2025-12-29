import turtle

turtle.bgcolor("lightyellow")

t = turtle.Turtle()
t.pensize(3)

for i in range(2):
    t.forward(300)   # length
    t.right(90)
    t.forward(150)   # width
    t.right(90)

turtle.done()
