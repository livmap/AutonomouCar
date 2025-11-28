import math
import random

class RoadCar:

    def __init__(self, x, y, color):
        self.width = 50
        self.height = 100
        self.x = x
        self.y = random.randint(-2000, -100)
        self.color = color
        self.speed = 1
        self.torque = 1
        self.angle = 0

    def update(self, dt):
        # Update position based on speed and angle
        self.y += self.speed 


