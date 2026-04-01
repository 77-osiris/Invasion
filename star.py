import pygame
from pygame.sprite import Sprite

class Star(Sprite):

    def __init__(self, stars):
        super().__init__()
        self.screen = stars.screen
        
        self.image = pygame.image.load('images/new_death_star.png')
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)
