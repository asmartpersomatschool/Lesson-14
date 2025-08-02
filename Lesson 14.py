#Write a program to set screen size, colour for turtle graphics and draw a polygon using turtle?
"""import turtle
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(300,400)
polygon = turtle.Turtle()
num_sides = 6
side_length = 70
angle = 360.0 / num_sides
for i in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)
turtle.done()"""
#Write a program to draw a star using a turtle?
"""import turtle
turtle.Screen().bgcolor("Aqua")
board = turtle.Turtle()
board.forward(100)
board.left(120)
board.forward(100)
board.left(120)
board.forward(100)
board.penup()
board.right(150)
board.forward(50)
board.pendown()
board.right(90)
board.forward(100)
board.right(120)
board.forward(100)
board.right(120)
board.forward(100)
turtle.done()"""
#Write a program to draw a square inside a square?
"""import turtle
spiral = turtle.Screen()
spiral.bgcolor("red") 
spiral.title("The Ultimate Spiral")
spiral_pen = turtle.Turtle()
size = 0
while True:
    for i in range(4):
        spiral_pen.fd(size+1)
        spiral_pen.left(90)
        size = size - 5
    size = size + 1"""
#Write a program to draw a triangle inside a triangle?
"""import turtle
spiral = turtle.Screen()
spiral.bgcolor("red") 
spiral.title("The Ultimate Spiral")
spiral_pen = turtle.Turtle()
size = 0
while True:
    for i in range(4):
        spiral_pen.fd(size+1)
        spiral_pen.left(120)
        size = size - 5
    size = size + 1"""
#Extra Activity 1
"""import turtle
load = turtle.Screen()
load.bgcolor("orange")
turtle.color("red")
turtle.speed(5)
for i in range(100):
    turtle.circle(5*i)
    turtle.circle(-5*i)
    turtle.left(i)
turtle.exitonclick()"""
#Extra Activity 2
import turtle
colors = ["red", "purple", "blue", "green", "orange", "yellow"]
pen = turtle.Pen()
turtle.bgcolor("black")
for x in range(360):
    pen.pencolor(colors[x % 6])
    pen.width(x/100 + 1)
    pen.forward(x)
    pen.left(59)