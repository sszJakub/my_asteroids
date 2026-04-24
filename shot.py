from circleshape import *

class Shot(CircleShape):
	def __init__(self):
		super().__init__()

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius)	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * 	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
