import pygame
pygame.init()
import random

# Création de la Classe qui va gérer les monstres sur le jeu
class Monstre(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        switch = { # Création de différents types de monstre aléatoirement
            1: lambda: self.stats(100, 100, 35, "assets/monstres/monstre-1.png", 150, 170, 1.5),
            2: lambda: self.stats(150, 150, 15, "assets/monstres/monstre-2.png", 200, 150, 1),
            3: lambda: self.stats(100, 100, 25, "assets/monstres/monstre-3.png", 160, 170, 2),
            4: lambda: self.stats(100, 100, 15, "assets/monstres/monstre-4.png", 150, 150, 3),
            5: lambda: self.stats(250, 250, 50, "assets/monstres/monstre-5.png", 180, 200, 0.6)
        }
        switch[random.randint(1, 5)]()
        
        self.last_attack_time = 0
        
    # Fonction de création des monstres
    def stats(self, health, max_health, attack, image_path, scale_x, scale_y, vitesse):
            # Stats du monstre
            self.health = health
            self.max_health = max_health
            self.attack = attack
            
            # Image et hitbox du monstre 
            self.image = pygame.image.load(image_path)
            self.image = pygame.transform.scale(self.image, (scale_x, scale_y))
            self.rect = self.image.get_rect()
            
            # Vitesse
            self.vitesse = vitesse
            
            # Position du monstre
            self.rect.x = 1000 + random.randint(0, 300)
            self.rect.y = 600
            self.groupe_monstres = pygame.sprite.Group()
            
            # Compensation de la hauteur de la barre de vie (si deux monstres sont au même endroit)
            self.offset = random.randint(0, 50)
            
    # Affichage de la barre de vie des monstres
    def draw_health_bar(self, window):
        # Constantes
        bar_length = self.rect.width
        bar_height = 5
        health_bar_width = int(bar_length * (self.health / self.max_health))

        pygame.draw.rect(window, (255, 255, 255), [self.rect.x, self.rect.y - 10 - self.offset, bar_length, bar_height]) # Barre de vie totale
        pygame.draw.rect(window, (255,   0,   0), [self.rect.x, self.rect.y - 10 - self.offset, health_bar_width, bar_height]) # Barre de vie restante
        
    # Déplacement des mosntres
    def move_left(self):
        self.rect.x -= self.vitesse
        if self.rect.x <= 200:
            self.vitesse = 0
    
    # Vérification des collisions entre la flèche et le monstre
    def check_hit(self, arrow_x, arrow_y, dmg):
        if self.rect.x <= arrow_x <= self.rect.x+self.rect.width and self.rect.y <= arrow_y <= self.rect.y+self.rect.height: # gobelin hitbox
            self.health -= dmg
            if self.health <= 0:
                self.kill()  
                del self
            return 1
        return 0
    
    # vérification du cooldown de 1s entre les attaques de monstre
    def can_attack(self, current_time):
        return current_time - self.last_attack_time >= 1000  

    # Mise à jour du timestamp de la dernière attaque de monstre
    def last_attack(self, current_time):
        self.last_attack_time = current_time
        
    # Réintialisation des monstres
    def reset(self):
        # Suppression des montres
        self.monsters_group.empty() 
        # Réinitialisation le taux d'apparition des monstres
        self.spawn_rate = 5  # 