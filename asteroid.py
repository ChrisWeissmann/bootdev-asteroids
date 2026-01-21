import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH
from logger import log_event
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
  def __init__(self, x, y, radius):
    super().__init__(x,y, radius)

  def draw(self, screen):
    pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

  def update(self, dt):
    self.position += self.velocity * dt

  def split(self):
    self.kill()
    if self.radius <= ASTEROID_MIN_RADIUS:
      return
    log_event("asteroid_split")
    new_angle = random.uniform(20,50)
    new_astroid_1_vector = self.velocity.rotate(new_angle)
    new_astroid_2_vector = self.velocity.rotate(-new_angle)
    new_astroid_radius = self.radius - ASTEROID_MIN_RADIUS
    asteroid_1 = Asteroid(self.position.x, self.position.y, new_astroid_radius)
    asteroid_1.velocity = new_astroid_1_vector * 1.2
    asteroid_2 = Asteroid(self.position.x, self.position.y, new_astroid_radius)
    asteroid_2.velocity = new_astroid_2_vector * 1.2


    