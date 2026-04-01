import pygame.font

class Button:
    '''A class to build buttons for the game'''

    def __init__(self, game, msg):
        '''Initialise button attributes'''
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()

        # Set the dimensions and properties for the button
        self.width, self.height = 200, 50
        self.button_color = (0, 135, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)

        # Build the button's rect obhect and center it
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        # The button message needs to be prepared only once
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        '''Turn msg into a rendered image and center text on the button'''
        self.msg_image = self.font.render(msg, True, self.text_color, 
                                          self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        '''Draw a blank button and then draw message'''
        self.screen.fill(self.button_color, self.rect)
        self.msg_image_rect.center = self.rect.center
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def draw_easy_button(self):
        '''Draw a blank button and then draw message above medium button'''
        offset = self.rect.height * 1.5
        self.rect.centerx = self.screen_rect.centerx
        self.rect.centery = self.screen_rect.centery - offset
        self.draw_button()

    
    def draw_medium_button(self):
        '''Draw a blank button and then draw message in center of screen'''
        self.draw_button()

    
    def draw_hard_button(self):
        '''Draw a blank button and then draw message underneat the medium button'''
        offset = self.rect.height * 1.5
        self.rect.centerx = self.screen_rect.centerx
        self.rect.centery = self.screen_rect.centery + offset
        self.draw_button()