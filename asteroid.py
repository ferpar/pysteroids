import pygame
from random import uniform
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape

class Asteroid(CircleShape):
  def __init__(self, x:float, y:float, radius: float) -> None:
    super().__init__(x, y, radius)

  def draw(self, screen: pygame.Surface):
    pygame.draw.circle(
      screen, 
      "white", 
      self.position,
      self.radius,
      LINE_WIDTH 
      )
    

  def update(self, dt: float):
    self.position += self.velocity*dt

  def split(self):
    self.kill()
    if self.radius < ASTEROID_MIN_RADIUS:
      return
    log_event("asteroid_split")
    random_angle = uniform(20, 50)
    first_half_velocity = self.velocity.rotate(random_angle)
    second_half_velocity = self.velocity.rotate(-random_angle)
    new_asteroids_radius = self.radius - ASTEROID_MIN_RADIUS 
    split_asteroid_one = Asteroid(self.position.x, self.position.y, new_asteroids_radius)
    split_asteroid_one.velocity = first_half_velocity * 1.2
    split_asteroid_two = Asteroid(self.position.x, self.position.y, new_asteroids_radius)
    split_asteroid_two = second_half_velocity * 1.2

