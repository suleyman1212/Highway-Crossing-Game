from turtle import Turtle
import random

class Avto(Turtle):
    def __init__(self):
        super().__init__()
        self.barve = ["red", "green", "blue", "yellow", "orange", "purple", "cyan"]
        self.shape("square")
        self.shapesize(1, 2)
        self.color(random.choice(self.barve))
        self.penup()