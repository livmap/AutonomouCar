class SteeringWheel:
    def __init__(self, height):
        self.angle = 0  # Steering angle in degrees
        self.radius = 20
        self.x = 50
        self.y = height - 50
        self.color = (200, 200, 200)

    def turn_left(self, delta):
        self.angle -= delta
        if self.angle < -45:
            self.angle = -45  # Limit steering angle to -45 degrees

    def turn_right(self, delta):
        self.angle += delta
        if self.angle > 45:
            self.angle = 45  # Limit steering angle to 45 degrees

    def center(self):
        self.angle = 0  # Center the steering wheel