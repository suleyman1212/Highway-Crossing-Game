from turtle import Turtle

class Level(Turtle):
    def __init__(self):
        super().__init__()
        self.vrednost = 1
        self.hideturtle()
        self.penup()
        self.posodobi()

    def povisaj(self):
        self.vrednost += 1
        self.posodobi()

    def posodobi(self):
        self.clear()
        self.goto(-380, 240)
        self.write(arg=f"Level: {self.vrednost}", font=("courier", 28, "normal"))

    def konec(self):
        self.goto(0, 0)
        self.write(arg=f"KONEC", align="center", font=("courier", 28, "normal"))