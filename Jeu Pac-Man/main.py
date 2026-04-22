import pygame
from constantes import *
from pacman import Pacman
from plateau import Plateau
pygame.init()

# Le main joue un peu le role du chef d'orchestre. Grâce à lui on va pouvoir appeler les autres classes
# On a commencé par créer une fenetre de jeu, c'est dans cette fenetre que tout ce passera.


fenetre = pygame.display.set_mode((LARGEUR, HAUTEUR)) 
pygame.display.set_caption("Jeu Pac-Man créer par DRIOUACH Massine")

Horloge = pygame.time.Clock()

pacman = Pacman()

plateau = Plateau()


running = True #running c'est la boucle du jeu, tant que running = true le jeu tourne
while running:
    for event in pygame.event.get(): # cette instruction fait qu'à chaque de boucle pygame va collecter tte les données de ce qui c'est passé durant la boucle
        if event.type == pygame.QUIT:
            running = False
    fenetre.fill(NOIR)
    pacman.bouger()
    pacman.dessiner(fenetre)
    plateau.dessiner(fenetre)
    pacman.dessiner(fenetre)
    pygame.display.flip()
    Horloge.tick(60) #rajout de cette instruction car sinon le jeu tournerait à 100% de ses capacités et consommerai la totatilité du CPU donc on limite à 60 fps

pygame.quit()

