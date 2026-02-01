import pygame

class Tower(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        # Stats de la tour
        self.health = 1000
        self.max_health = 1000
        
        # Image + Hitbox
        self.image = pygame.image.load("assets/images/tower.png")
        self.image = pygame.transform.scale(self.image, (537, 465))
        self.rect = self.image.get_rect()
        self.rect.x = -150
        self.rect.y = 400

    # Méthode pour dessiner la barre de vie
    def draw_health_bar(self, screen):
        # Constantes
        bar_length = 200
        bar_height = 5
        health_bar_width = int(bar_length * (self.health / self.max_health))
        
        pygame.draw.rect(screen, (255, 255, 255), [self.rect.x+175, self.rect.y - 75, bar_length, bar_height]) # Barre de vie totale
        pygame.draw.rect(screen, (0, 255, 0), [self.rect.x+175, self.rect.y - 75, health_bar_width, bar_height]) # Barre de vie restante
        
        # Ecriture des points de vie
        img = pygame.font.SysFont("Rockwell",20).render("Points de vie: "+str(self.health), True, (0, 0, 0))
        screen.blit(img, (self.rect.x+175, self.rect.y-100))
    
    # Méthode pour diminuer les points de vie de la tour
    def take_damage(self, damage):
        self.health -= damage
        # Si la tour est morte, retournes 1
        if self.health <= 0:
            self.health = 0
            return 1
        return 0

    # Réinitialiser des points de vie de la tour
    def reset_health(self):
        self.health = self.max_health
