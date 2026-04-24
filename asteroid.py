from circleshape import *
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event
import random

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt

	def collides_with(self, other):
		distance = pygame.math.Vector2.distance_to(self.position, other.position)
		return distance < self.radius + other.radius
	
	def asteroid_split(self):
		if self.radius <= ASTEROID_MIN_RADIUS:
			self.kill()
			return
		else:
			self.kill()
			log_event("asteroid_split")
			random_angle = random.uniform(20, 50)
			self.velocity_1 = self.velocity.rotate(random_angle)
			self.velocity_2 = self.velocity.rotate(-random_angle)
			asteroid_1 = Asteroid(self.position.x, self.position.y, self.radius / 2)
			asteroid_1.velocity = self.velocity_1 * 1.2
			asteroid_2 = Asteroid(self.position.x, self.position.y, self.radius / 2)
			asteroid_2.velocity = self.velocity_2 * 1.2

