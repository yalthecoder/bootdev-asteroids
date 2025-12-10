from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
from circleshape import CircleShape
import math
import random
import pygame
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0 
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def rotate(self, rotation):
        self.rotation = rotation
    def split(self):
        self.kill()
        if self.radius>ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            rotation = random.uniform(20, 50)
            asteroid1 = Asteroid(self.position.x, self.position.y, self.radius-ASTEROID_MIN_RADIUS)
            asteroid2 = Asteroid(self.position.x, self.position.y, self.radius-ASTEROID_MIN_RADIUS)
            asteroid1.velocity = self.velocity.rotate(rotation)*1.2
            asteroid2.velocity = self.velocity.rotate(-1*rotation)*1.2
    def move(self, dt):
        self.position += pygame.Vector2(dt*math.cos(((self.rotation+90)/180)*math.pi)*1, dt*math.sin(((self.rotation+90)/180)*math.pi)*1)
    def update(self, dt):
        self.position += self.velocity*dt