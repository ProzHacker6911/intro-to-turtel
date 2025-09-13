import turtle
turtle.Screen().bgcolor("white")
turtle.Screen().setup(300,400)
turtle.shape("turtle")
x = turtle.Turtle()
num_sides = 8
side_length = 70
angle = 360 / num_sides
for i in range(num_sides):
    x.forward(side_length)
    x.right(angle)
turtle.done()