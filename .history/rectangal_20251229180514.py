import turtle

turtle.bgcolor("lightyellow")

t = turtle.Turtle()
t.pensize(3)
t.color("blue")

for i in range(2):
    t.forward(300) 
    t.right(90)
    t.forward(150)  
    t.right(90)

turtle.done()
