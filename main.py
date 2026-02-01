import pygame
import time
import random

from classes.game import Game 
from classes.button import Button
from classes.arrow import *

pygame.init()

### Constantes
SCREEN_WIDTH = 1500
SCREEN_HEIGHT = 900
SCORE=0
TEXT_SCORE = (255, 0, 0)
last_score_increase_time = time.time()

# Couleurs
TEXT_COL = (250, 250, 250)
TEXT_COL2 = (100,100,100)

# Polices
font = pygame.font.SysFont("Rockwell",35) # police + taille
font_score = pygame.font.SysFont("Chiller",35)
font_credit = pygame.font.SysFont("Rockwell", 25)
game_over_font = pygame.font.SysFont("Rockwell", 60)

# Touches
key_s_pressed = False
key_z_pressed = False
key_c_pressed = False
key_entre_pressed = False

# Création de la fenêtre
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Goblins Tower Defense")

# chargement des images des bouttons
resume_img = pygame.image.load("assets/menu/NEW_GAME.png").convert_alpha()
options_img = pygame.image.load("assets/menu/button_options.png").convert_alpha()
quit_img = pygame.image.load("assets/menu/exit.png").convert_alpha()
back_img = pygame.image.load("assets/menu/exit.png").convert_alpha()

# création des instances des boutons
resume_button = Button(600, 125, resume_img, 1) # position x, y, image, 1 pour l'afficher
options_button = Button(600, 250, options_img, 1)
quit_button = Button(600, 375, quit_img, 1)
back_button = Button(600, 450, back_img, 1)

# La fonction rend le texte en utilisant la police et la couleur fournies, puis le blit (dessine) sur l'écran aux coordonnées spécifiées (x, y).
def draw_text(text, font, TEXT_COL, x, y): 
    img = font.render(text, True, TEXT_COL)
    screen.blit(img, (x, y))

# pour la musique
son=0.3 
pygame.mixer.music.load("assets/sons/Glorious Morning.mp3")
pygame.mixer.music.set_volume(son)  # Fixer le volume
pygame.mixer.music.play(-1)  # Jouer en boucle indéfiniment

# boucle et fonctions du jeu
game_paused = False
menu_state = "main"
run = True
musique = True
endgame = False

rang ="Novice"
arrow_list = []

clock = pygame.time.Clock()
last_shot_time = 0
cooldown = 500 # ms


# Création de l'instance de la classe Game
game = Game()

# Méthode pour recommencer une partie
def restart_game():
    global endgame 
    global SCORE
    global arrow_list
    global game_paused
    global last_shot_time
    SCORE = 0
    
    game_paused = False
    arrow_list = []
    
    last_shot_time = 0
    pygame.time.set_timer(pygame.USEREVENT, int(game.spawn_rate * 1000))
    
    game.reset()
    endgame=False


# Timer pour l'apparition des monstres
pygame.time.set_timer(pygame.USEREVENT, int(game.spawn_rate * 1000))

while run :
    if not endgame:
        # Chargement des images
        image = pygame.image.load('assets/images/background.jpg').convert() # Fond d'écran
        image = pygame.transform.scale(image, (SCREEN_WIDTH, SCREEN_HEIGHT)) # Redimensionnement
        perso = pygame.image.load('assets/images/squelette.png') # Archer

        # Dessin de l'image sur l'écran
        screen.blit(image, (0, 0))
        screen.blit(perso, (55, 330))

    # -------------------------------------
        if game_paused:
            
            # menu principal
            if menu_state == "main":
                # Logique des bouttons
                if resume_button.draw(screen):
                    game_paused = False
                if options_button.draw(screen):
                    menu_state = "options"
                if quit_button.draw(screen):
                    run = False
                    
            # menu d'options
            if menu_state == "options":
                # Affichage des paramètres
                draw_text("Press C to cut the volume", font, TEXT_COL2,500, 150)
                draw_text("Press Z to increase the volume", font, TEXT_COL2,500, 220)
                draw_text("Press S to lower the volume", font, TEXT_COL2,500, 290)
                if back_button.draw(screen):
                    menu_state = "main"
                    
        # Jeu non en pause
        else:
            draw_text("Press SPACE to pause", font, TEXT_COL,1000, 10)
            
            # ----------------------------------------
            # Déplacez les monstres vers la gauche
            for monstre in game.monsters_group:
                game.move_monsters_left()
                i=0
                for arrow in arrow_list:
                    if monstre.check_hit(arrow.x, arrow.y, 50):
                        arrow_list.pop(i)
                    i+=1
                    
            
            
                    
        # Affichage des monstres et de la tour
        game.draw(screen)
        for monstre in game.monsters_group:
            monstre.draw_health_bar(screen)
            
        game.tower.draw_health_bar(screen)

        # Gestion et ajustement du son
        if key_s_pressed:  # Diminuer le volume (>0)
            son = max(0, son - 0.025) 
            pygame.mixer.music.set_volume(son)
        elif key_z_pressed:  # Augmenter le volume (<1)
            son = min(1, son + 0.025) 
            pygame.mixer.music.set_volume(son)
        elif key_c_pressed: # Couper le son
            son = 0 
            pygame.mixer.music.set_volume(son)

        
        #event handler
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_paused = True
                if event.key == pygame.K_s:
                    key_s_pressed = True
                elif event.key == pygame.K_z:
                    key_z_pressed = True
                elif event.key == pygame.K_c:
                    key_c_pressed = True
            
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_s:
                    key_s_pressed = False
                elif event.key == pygame.K_z:
                    key_z_pressed = False
                elif event.key == pygame.K_c:
                    key_c_pressed = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if game_paused: break
                current_time = pygame.time.get_ticks()
                if current_time - last_shot_time >= cooldown: # Vérification du cooldown
                    if musique==True: # Son de la flèche
                        pygame.mixer.Sound("assets/sons/flèche_tire.mp3").play()
                    
                    # Création d'une nouvelle flèche
                    pos = pygame.mouse.get_pos()
                    new_arrow = Arrow(183, 414, pos)
                    arrow_list.append(new_arrow)
                    
                    # Mise à jour du timestamp du dernier tir
                    last_shot_time = current_time
            
            if event.type == pygame.USEREVENT:
                if game_paused: break
                game.spawn_monsters()
                pygame.time.set_timer(pygame.USEREVENT, int(game.spawn_rate * 1000))

        if not game_paused:
            # ----------------------------------------
            # Affichage de la trajectoire
            if arrow_list:
                arrow_list[-1].trail_draw()
                        
            # Check for goblins in front of the tower and reduce tower health accordingly
            monster_current_time = pygame.time.get_ticks()
            for monstre in game.monsters_group:
                if monstre.rect.x <= 200:
                    if monstre.can_attack(monster_current_time):
                        if game.tower.take_damage(monstre.attack):
                            endgame=True                
                        monstre.last_attack(monster_current_time)

            redrawWindow(arrow_list)
        
        # Affichage du score
        draw_text("Score = " + str(SCORE), font_score, (0, 0, 0), 20, 20)
        # Calcul du score en fonction du temps
        current_time = time.time()
        time_since_last_increase = current_time - last_score_increase_time
        if time_since_last_increase >= 1 and game_paused==False and endgame==False:
            SCORE += 10
            last_score_increase_time = current_time
        pygame.display.flip()
        
    else:
        # Dessiner le fond
        screen.blit(image, (0, 0))
        
        # Calcul du rang
        if SCORE<=300:
            rang="Novice"
        elif SCORE<=400:
            rang="Apprenti"
        elif SCORE<=550:
            rang="Chevalier"
        elif SCORE<=650:
            rang="Prince"
        elif SCORE<=800:
            rang="Roi"
        else:
            rang="Sorcier"
            
        # Affichage des informations de la partie
        draw_text("Game Over", game_over_font, (255, 0, 0), SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 50)
        draw_text("Score = " + str(SCORE), font_score, TEXT_COL, SCREEN_WIDTH // 2 - 70, SCREEN_HEIGHT // 2 + 20)
        draw_text("Rang atteint = " + rang, font_score, (255, 0, 0), SCREEN_WIDTH // 2 - 115, SCREEN_HEIGHT // 2 + 70)
        draw_text("Appuyer sur entrée si vous voulez rejouer", pygame.font.SysFont("Rockwell", 25), (255, 255, 255), SCREEN_WIDTH // 2 - 240, SCREEN_HEIGHT - 50)
        
        # Affichage des crédits
        draw_text("Crédits: ", game_over_font, (0, 0, 0), 10, 10)
        
        draw_text("Développeurs: ", font_credit, (0, 0, 0), 10, 75)
        draw_text("- Mathieu Danthine", font_credit, (0, 0, 0), 10, 100)
        draw_text("- Odysseas Faveaux-Karakosta", font_credit, (0, 0, 0), 10, 125)
        draw_text("- Nicolas Lefrancq", font_credit, (0, 0, 0), 10, 150)
        draw_text("- Thomas Soulliaert", font_credit, (0, 0, 0), 10, 175)
        draw_text("- Julien Skorupinski", font_credit, (0, 0, 0), 10, 200)
        
        draw_text("Musique: Glorious Morning - Waterflame", font_credit, (0, 0, 0), 10, 250)
        
        # Mettre à jour l'affichage
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:  # Touche Entrée
                    restart_game()
        pygame.display.flip()
pygame.quit()