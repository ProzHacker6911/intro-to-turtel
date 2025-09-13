import turtle
turtle.Screen().bgcolor("white")
turtle.Screen().setup(300,400)
x = turtle.Turtle()
size = 0
while True:
    for i in range(4):
        x.fd(size+1)
        x.left(90)
        size = size - 5
    size = size + 1
turtle.done()