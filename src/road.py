import pygame

class Road:
    def __init__(self, sW, sH, w, h, lanes, lane_width):
        self.screen_width = sW
        self.screen_height = sH
        self.width = w
        self.height = h
        self.lanes = lanes
        self.lane_width = lane_width
        self.adjust = self.screen_width // 2 - self.width // 2

    def draw(self, surface):
        road_color = (50, 50, 50)
        lane_color = (255, 255, 255)
        pygame.draw.rect(surface, road_color, (self.adjust, 0, self.width, self.height))
        for i in range(1, self.lanes):
            lane_x = (self.screen_width // 2 - self.width // 2) + i * self.lane_width
            pygame.draw.line(surface, lane_color, (lane_x, 0), (lane_x, self.height), 2)