import turtle

turtle.bgcolor("lightyellow")
turtle.beginfill()
t = turtle.Turtle()
t.pensize(5)
t.color("blue")

for i in range(2):
    t.forward(300) 
    t.right(90)
    t.forward(150)  
    t.right(90)

t.endfill()
turtle.done()
