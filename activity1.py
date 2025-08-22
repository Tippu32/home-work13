import turtle
turtle.Screen().bgcolor('Green')
turtle.Screen().screensize(300,400)
shape=turtle.Turtle()

sides=4
length=20
angle=360.0/sides

for i in range(sides):

 shape.forward(length)
 shape.right(angle)

turtle.done()