import math

class Car:

    def __init__(self, x, y, color, angle=0):
        self.width = 50
        self.height = 80
        self.x = x
        self.y = y
        self.color = color
        self.angle = angle
        self.speed = 1.5
        self.torque = 1

    def update(self, ang):
        # Update position based on speed and angle
  
        self.x += self.speed * math.sin(math.radians(ang))

    def accelerate(self, amount):
        self.speed += amount

    def brake(self, amount):
        self.speed -= amount
        if self.speed < 0:
            self.speed = 0

    def steer(self, angle_change):
        self.angle += angle_change

    def turn(self, angle):
        self.angle = angle

    