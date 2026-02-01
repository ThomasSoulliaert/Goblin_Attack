import pygame
import math

# Constantes
wScreen = 1500
hScreen = 900
GROUND_LEVEL = hScreen - 100

win = pygame.display.set_mode((wScreen, hScreen))

class Arrow(object):
    # Initialisation des variables de la flèche
    def __init__(self, x, y, pos):
        # Variables
        self.x = x
        self.y = y
        self.power = math.sqrt((pos[1] - y) ** 2 + (pos[0] - x) ** 2) / 50 # Formule du poids/force de la flèche (modifier le dénominateur pour alourdir/aléger la flèche)
        self.angle = findAngle(pos, self)
        self.time = 0
        self.trail = []  # Liste pour stocker la trajectoire
        
        # Définition de l'image de la flèche + ajustement
        self.image = pygame.image.load("assets/images/arrow.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (75, 50))
        self.original_image = self.image # Utilisé pour orienter la flèche

        # Composantes de vitesse initiales
        self.velx = math.cos(self.angle) * self.power
        self.vely = math.sin(self.angle) * self.power

    # Méthode générale pour redessiner les flèches
    def draw(self, win):
        self.update()
        # Orientation de la flèche en fonction de la trajectoire
        rotated_image = pygame.transform.rotate(self.original_image, -math.degrees(self.angle))
        new_rect = rotated_image.get_rect(center=self.original_image.get_rect(topleft=(self.x-(75/2), self.y-(50/2))).center)
        # Compensation pour centrer le rectangle au milieu de la flèche
        win.blit(rotated_image, new_rect.topleft)
    
    # Mise à jour de la flèche
    def update(self):
        # Vérification du niveau de la flèche par rapport au sol
        if self.y >= GROUND_LEVEL: 
            return
        
        # Mise à jour de la position de la flèche
        self.x += self.velx
        self.y -= self.vely
        self.vely -= 4.9 * 0.1
        
        # Mise à jour des variables en fonction de l'équation de la trajectoire de la flèche
        self.time += 0.01
        distX = self.velx * self.time
        distY = (self.vely * self.time) + ((-4.9 * (self.time ** 2)) / 2)
        self.x = round(distX + self.x)
        self.y = round(self.y - distY)
        self.trail.append((self.x, self.y))

        # Recalculer l'angle en fonction de la vitesse actuelle
        self.angle = math.atan2(-self.vely, self.velx)
    
    # Dessin de la trajectoire
    def trail_draw(self):
        for point in self.trail:
            pygame.draw.circle(win, (173, 216, 230), (point[0], point[1]), 2)

# Actualise les flèches sur la fenêtre
def redrawWindow(arrow_list): 
    for arrow_obj in arrow_list:
        arrow_obj.draw(win)
    pygame.display.update()

# Méthode pour trouver l'angle correct que devrait prendre la flèche
def findAngle(pos, arrow):
    sX = arrow.x
    sY = arrow.y
    try:
        angle = math.atan((sY - pos[1]) / (sX - pos[0]))
    except ZeroDivisionError:
        angle = math.pi / 2

    if pos[1] < sY and pos[0] > sX:
        angle = abs(angle)
    elif pos[1] < sY and pos[0] < sX:
        angle = math.pi - angle
    elif pos[1] > sY and pos[0] < sX:
        angle = math.pi + abs(angle)
    elif pos[1] > sY and pos[0] > sX:
        angle = (math.pi * 2) - angle

    return angle

# Suppression des flèches sur l'écran
def removeArrows(arrow_list):
    arrow_list.clear()