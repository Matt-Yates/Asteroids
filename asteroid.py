
from circleshape import *
from constants import *
from logger import *
import random
import pygame

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
       super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity*dt 
    
    def split(self):
        old_radius = self.radius
        current_position = self.position
        old_velocity = self.velocity
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        v1 = self.velocity.rotate(angle)
        v2 = self.velocity.rotate(-angle)
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(current_position.x, current_position.y, new_radius)
        asteroid2 = Asteroid(current_position.x, current_position.y, new_radius)
        asteroid1.velocity = v1 * 1.2
        asteroid2.velocity = v2 * 1.2 
        return   

