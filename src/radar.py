import math
import pygame

class Radar:
    def __init__(self, x, y, cW, cH, l, i):
        self.radius = 5
        self.cW = cW / 2
        self.cH = cH / 2
        self.ang = i * 0.1 * math.pi
        self.x = x + l * math.cos(self.ang)
        self.y = y + self.cH +  l * math.sin(self.ang)
        self.l = l
        self.color = (0, 0, 255)
        self.engage = 0

    def update(self, car_x):
        self.x = car_x + self.cW + self.l * math.cos(self.ang)
    def draw(self, surface):

        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)

    