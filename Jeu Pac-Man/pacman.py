import pygame
from constantes import *

class Pacman:
    def __init__(self):
        self.x = 300
        self.y = 300
        self.vitesse = 3 
        self.direction = "droite"

    def dessiner(self, fenetre):
        pygame.draw.circle(fenetre, JAUNE, (self.x, self.y), 15)
    
    def bouger(self): #comme son nom l'indique c'est justement pour que le pacman puisse bouger
        touches = pygame.key.get_pressed()

        if touches[pygame.K_RIGHT]:
            self.x += self.vitesse

        if touches[pygame.K_LEFT]:
            self.x -= self.vitesse

        if touches[pygame.K_UP]:
            self.y -= self.vitesse

        if touches[pygame.K_DOWN]:
            self.y += self.vitesse

        # permet de bloquer le pacman dans la fenetre càd qu'il peut pas sortir de "l'écran" grace aux instructions qu'on va faire juste en dessous
        # limite gauche
        if self.x < 15:
            self.x = 15

        # limite droite
        if self.x > LARGEUR - 15:
            self.x = LARGEUR - 15

        # limite haut
        if self.y < 15:
            self.y = 15

        # limite bas
        if self.y > HAUTEUR - 15:
            self.y = HAUTEUR - 15
    