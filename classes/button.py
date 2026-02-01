import pygame

class Button():
    # Initialisation des variables
	def __init__(self, x, y, image, scale):
		width = image.get_width()
		height = image.get_height()
		self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
		self.rect = self.image.get_rect()
		self.rect.topleft = (x, y)
		self.clicked = False

	# Méthode pour dessiner les bouttons
	def draw(self, surface):
		action = False
		# Position de la souris
		pos = pygame.mouse.get_pos()

		# Vérification des conditions de passage de la souris
		if self.rect.collidepoint(pos):
			if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
				self.clicked = True
				action = True

		# Vérification des conditions de clic de la souris
		if pygame.mouse.get_pressed()[0] == 0:
			self.clicked = False

		# Dessin du boutton sur l'écran
		surface.blit(self.image, (self.rect.x, self.rect.y))

		return action