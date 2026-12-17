import turtle
turtle.Screen().bgcolor("yellow")
turtle.Screen().setup(300,400)
p=turtle.Turtle()
p.width(10)
p.color("red")
num_sides=5
side_lenght=102
angle=144/num_sides
for i in range(num_sides):
    p.forward(side_lenght)
    p.right(angle)

turtle.done()