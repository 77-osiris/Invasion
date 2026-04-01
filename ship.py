import pygame
from pygame.sprite import Sprite

class Ship(Sprite):

    def __init__(self, game):
        super().__init__()
        self.screen = game.screen
        self.screen_rect = game.screen.get_rect()
        self.settings = game.settings

        # load the ship and its rect
        self.image = pygame.image.load("./images/spaceship_small.png")
        self.rect = self.image.get_rect()

        # set initial starting position to center bottom of screen rect
        self.rect.midbottom = self.screen_rect.midbottom

        # Store a float for the ships exact horizontal position
        self.x = float(self.rect.x)

        # Movement falgs, start with a ship thats not moving
        self.moving_right = False
        self.moving_left = False

    def center_ship(self):
        '''Center the ship on the screen'''
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    
    def update(self):
        '''Update the ships positions based on movement flag'''
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        
        self.rect.x = self.x


    def blitme(self):
        self.screen.blit(self.image, self.rect)
