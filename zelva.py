from turtle import Turtle

class Zelva(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("blue")
        self.penup()
        self.shapesize(2, 2)
        self.setheading(90)
        self.goto(0, -270)

    def resetiraj_zelvo(self):
        self.goto(0, -270)