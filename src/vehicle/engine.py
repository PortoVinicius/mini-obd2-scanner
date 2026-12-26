
import random


class VirtualEngine:
    """
    Simulates engine operating parameters.
    """

    def __init__(self):
        self.rpm = 900
        self.speed = 0
        self.temperature = 70
        self.load = 15

    def update(self):
        # Simulate RPM variation
        self.rpm += random.randint(-200, 350)
        self.rpm = max(800, min(self.rpm, 4500))

        # Simulate vehicle speed
        self.speed += random.randint(-5, 8)
        self.speed = max(0, min(self.speed, 120))

        # Simulate engine temperature
        if self.temperature < 90:
            self.temperature += 0.2

        # Simulate engine load
        self.load = random.randint(10, 85)

    def get_data(self):
        return {
            "rpm": self.rpm,
            "speed": self.speed,
            "temperature": round(self.temperature),
            "load": self.load
        }
