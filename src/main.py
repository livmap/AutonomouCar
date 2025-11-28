import random
import pygame
import sys
import math

from car import Car
from road import Road
from roadCar import RoadCar
from steeringwheel import SteeringWheel
from radar import Radar
from PID import PIDController
from utilities import collide

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Autonomous Car Simulation")

car = Car(WIDTH // 2 - 20, HEIGHT // 2, (255, 0, 0))
road = Road(WIDTH, HEIGHT, WIDTH / 3, HEIGHT, 3, WIDTH // 9)
steeringWheel = SteeringWheel(HEIGHT)
targetX = 500

autopilot = False
font = pygame.font.Font(None, 36)
text_surface = font.render('AutoPilot: OFF', True, (255, 255, 255))
text_rect = text_surface.get_rect()
text_rect.center = (100, 100)  

controller = PIDController(car.x, targetX, car.x, autopilot)
previousX = 0

roadCars = []
radar1 = []
radar2 = []
radar3 = []

for i in range(20):
    radar1.append(Radar(car.x, car.y, car.width, car.height,150, i))
    radar2.append(Radar(car.x, car.y, car.width, car.height,120, i))
    radar3.append(Radar(car.x, car.y, car.width, car.height,80, i))

for i in range(3):
    roadCar = RoadCar(road.adjust + 20 + i * road.lane_width, -i * 150, (0, 255, 0))
    roadCars.append(roadCar)

# Colors
BACKGROUND = (20, 30, 50)

font = pygame.font.SysFont(None, 36)

# Main game loop
clock = pygame.time.Clock()
running = True

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                if autopilot:
                    autopilot = False
                    text_surface = font.render('AutoPilot: OFF', True, (255, 255, 255))
                else:
                    autopilot = True
                    text_surface = font.render('AutoPilot: ON', True, (255, 255, 255))

    

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        # Move left
        steeringWheel.turn_left(5)
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        # Move right
        steeringWheel.turn_right(5)
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        car.accelerate(car.torque)
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        car.brake(car.torque)
    # Draw everything
    
    screen.fill(BACKGROUND)
    road.draw(screen)
    previousX = car.x
    car.update(steeringWheel.angle)  # Assuming 60 FPS for dt
    for roadCarItem in roadCars:
        roadCarItem.update(1/60)
        pygame.draw.rect(screen, roadCarItem.color, (roadCarItem.x, roadCarItem.y, roadCarItem.width, roadCarItem.height))
        if roadCarItem.y > HEIGHT:
            roadCarItem.y = random.randint(-2000, -100)
    pygame.draw.rect(screen, car.color, (car.x, car.y, car.width, car.height))
    pygame.draw.circle(screen, steeringWheel.color, (int(steeringWheel.x), int(steeringWheel.y)), int(steeringWheel.radius))
    pygame.draw.line(screen, (0, 0, 0), (steeringWheel.x, steeringWheel.y), 
                     (steeringWheel.x + steeringWheel.radius * math.sin(math.radians(steeringWheel.angle)), 
                      steeringWheel.y - steeringWheel.radius * math.cos(math.radians(steeringWheel.angle))), 5)

    for roadItem in roadCars:
        if collide(car.x, car.y, car.width, car.height, roadItem.x, roadItem.y, roadItem.width, roadItem.height):
            car.color = (255, 0, 100)
            break
        else:
            car.color = (255, 0, 0)
    for radarItem in radar1:
        
        for rCar in roadCars:
            if radarItem.x > rCar.x and radarItem.x < (rCar.x + rCar.width):
                if radarItem.y > rCar.y and radarItem.y < (rCar.y + rCar.height):
                    radarItem.color = (255, 100, 0)
                    radarItem.engage = 1
                    break
                else: 
                    radarItem.color = (0, 0, 255)
            else:
                radarItem.color = (0, 0, 255)

        radarItem.draw(screen)
        radarItem.update(car.x)

    for radarItem in radar2:

        for rCar in roadCars:
            if radarItem.x > rCar.x and radarItem.x < (rCar.x + rCar.width):
                if radarItem.y > rCar.y and radarItem.y < (rCar.y + rCar.height):
                    radarItem.color = (255, 100, 0)
                    radarItem.engage = 1
                    break
                else: 
                    radarItem.color = (0, 0, 255)
            else:
                radarItem.color = (0, 0, 255)
        radarItem.update(car.x)
        radarItem.draw(screen)

    for radarItem in radar3:

        for rCar in roadCars:
            if radarItem.x > rCar.x and radarItem.x < (rCar.x + rCar.width):
                if radarItem.y > rCar.y and radarItem.y < (rCar.y + rCar.height):
                    radarItem.color = (255, 100, 0)
                    radarItem.engage = 1
                    break
                else: 
                    radarItem.color = (0, 0, 255)
            else:
                radarItem.color = (0, 0, 255)
        radarItem.update(car.x)
        radarItem.draw(screen)

    controller.cX = car.x
    controller.pX = previousX

    if autopilot:
        steeringWheel.angle = controller.evaluate()
        if abs(controller.error) < 7:
            num = random.randint(0, WIDTH - car.width)
            while abs(targetX - num) < 100:
                num = random.randint(0, WIDTH - car.width)
            targetX = num 
            controller.gtX = targetX
        pygame.draw.rect(screen, (0, 255, 0), (targetX, 0, 2, HEIGHT))
    
    screen.blit(text_surface, text_rect)
    pygame.display.flip()
    # Cap the frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit()