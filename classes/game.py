import random
import time
import pygame

from classes.monster import Monstre
from classes.tower import Tower

class Game:
    # Initialisation des variables
    def __init__(self):
        # Variables de jeu pour les monstres
        self.monsters_group = pygame.sprite.Group()
        self.spawn_rate = 5
        self.minimum_spawn_rate = 1
        
        # Variables de jeu pour la tour
        self.tower = Tower()
        self.tower_group = pygame.sprite.Group()
        self.tower_group.add(self.tower)
    
    # Réinitialisation des états du jeu
    def reset(self):
        # Supprimer des monstres et de la tour
        self.monsters_group.empty()  
        self.tower_group.empty()
        
        # Réinitialisation du taux d'apparition des monstres
        self.spawn_rate = 5  
        
        # Recréer d'une nouvelle instance de la tour
        self.tower = Tower() 
        self.tower_group.add(self.tower) 
        
    # Méthode pour faire apparaitre un monstre
    def spawn_monsters(self):
        # Apparition d'un monstre
        monster = Monstre()
        self.monsters_group.add(monster)
        
        # Mise à jour du taux d'apparition
        if self.spawn_rate > self.minimum_spawn_rate: 
            self.spawn_rate -= 0.2
            self.spawn_rate += random.uniform(-0.15, 0.15)
            if self.spawn_rate < self.minimum_spawn_rate:
                self.spawn_rate = self.minimum_spawn_rate

    # Méthode pour le déplacement des monstres
    def move_monsters_left(self):
        for monster in self.monsters_group:
            monster.move_left()
                

    # Affichage de la tour et des monstres
    def draw(self, screen):
        self.monsters_group.draw(screen)
        self.tower_group.draw(screen)

