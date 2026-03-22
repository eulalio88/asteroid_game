import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return        
        log_event("asteroid_split")
        spawn_angle = random.uniform(20, 50)            
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_ast1 =  Asteroid(0, 0, new_radius)
        new_ast2 = Asteroid(0, 0, new_radius)
        new_ast1.position = self.position.copy()
        new_ast2.position = self.position.copy() 
        new_ast1.velocity = self.velocity.copy().rotate(spawn_angle) * ASTEROID_SPAWN_ACCEL
        new_ast2.velocity = self.velocity.copy().rotate(-spawn_angle) * ASTEROID_SPAWN_ACCEL
                    

        

