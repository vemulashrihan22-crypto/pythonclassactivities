import turtle
wn=turtle.Screen()
wn.bgcolor("light blue")
pen=turtle.Turtle()
size=0
while True:
    for i in range(4):
        pen.fd(size+1)
        pen.left(23)
        size=size+5
    size=size-1
    

