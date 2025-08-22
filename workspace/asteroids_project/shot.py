import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS, SCREEN_WIDTH, SCREEN_HEIGHT

class Shot(CircleShape, pygame.sprite.Sprite):
	containers = ()

	def __init__(self, x: float, y: float, velocity: pygame.Vector2):
		CircleShape.__init__(self, x, y, SHOT_RADIUS)
		pygame.sprite.Sprite.__init__(self, self.containers)
		self.velocity = velocity

	def wrap(self, w: int, h: int):
		if self.position.x < 0:
			self.position.x += w
		elif self.position.x > w:
			self.position.x -= w
		if self.position.y < 0:
			self.position.y += h
		elif self.position.y > h:
			self.position.y -= h

	def update(self, dt: float):
		self.position += self.velocity * dt
		self.wrap(SCREEN_WIDTH, SCREEN_HEIGHT)
