from constants import LINE_WIDTH
from constants import SHOT_RADIUS
from circleshape import CircleShape
import math
import pygame
class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.rotation = 0 
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def rotate(self, rotation):
        self.rotation = rotation
    def move(self, dt):
        self.position += pygame.Vector2(dt*math.cos(((self.rotation+90)/180)*math.pi)*1, dt*math.sin(((self.rotation+90)/180)*math.pi)*1)
    def update(self, dt):
        self.position += self.velocity*dt