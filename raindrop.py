import pygame
from pygame.sprite import Sprite

class Raindrop(Sprite):

    def __init__(self, raindrops):
        super().__init__()
        self.screen = raindrops.screen
        self.settings = raindrops.settings
        self.screen_rect = self.screen.get_rect()
        
        self.image = pygame.image.load('images/raindrop.png')
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.y = float(self.rect.y)

    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return (self.rect.bottom >= screen_rect.bottom)
    
    def update(self):
        '''make the rain fall'''
        self.y += self.settings.rain_speed
        self.rect.y = self.y

        if self.rect.top > self.screen_rect.bottom:
            self.kill()
