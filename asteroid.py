import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event
import random
class Asteroid(CircleShape):
    def __init__(self, x:float, y: float, radius: float) ->None:
        super().__init__(x,y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <ASTEROID_MIN_RADIUS:
            return #self.asteroid.kill()
        else:
            log_event("asteroid_split")
            random_angle= random.uniform(20,50)
            velocity_mini_ast_1=self.velocity.rotate(random_angle)
            velocity_mini_ast_2=self.velocity.rotate(random_angle*-1)
            splited_radius= self.radius - ASTEROID_MIN_RADIUS
            mini_ast_1=Asteroid(self.position.x, self.position.y, splited_radius)
            mini_ast_2=Asteroid(self.position.x, self.position.y, splited_radius)
            mini_ast_1=velocity_mini_ast_1*1.2
            mini_ast_2=velocity_mini_ast_2*1.2
