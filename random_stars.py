#star.py
import pygame
import sys
from settings import Settings
from star import Star
from random import randint

class Stars:
    '''Overall class to manage star program'''

    def __init__(self):
        '''Overall class to manage programs assets and behaviours'''
        self.settings = Settings()
        self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        self.settings.screen_width, self.settings.screen_height = self.screen.get_rect().size
        self.clock = pygame.time.Clock()
        self.stars = pygame.sprite.Group()
        self._create_star_grid()

    def run_stars(self):
        '''Start the program'''
        while True:
            self._check_events()
            self._update_screen()

    def _check_events(self):
        '''Event Listener'''
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

    def _check_keydown_events(self, event):
        if event.key == pygame.K_ESCAPE:
            sys.exit()

    def _create_star_grid(self):
        '''Create the star grid'''
        star = Star(self)
        star_width, star_height = star.rect.size

        current_x, current_y = star_width, star_height
        while current_y < (self.settings.screen_height - 2 * star_height) and current_y > 0:
            while current_x < (self.settings.screen_width - 2 * star_width) and current_x > 0:
                self._create_star(current_x, current_y)
                ran_num = randint(1, 10)
                current_x += ran_num * star_width
            
            current_x = star_width
            ran_num2 = randint(1, 10)
            current_y += ran_num2 * star_height

    def _create_star(self, x_position, y_position):
        new_star = Star(self)
        new_star.x = x_position
        new_star.rect.x = x_position
        new_star.rect.y = y_position
        self.stars.add(new_star)


    def _update_screen(self):
        self.screen.fill(self.settings.bg_colour)
        self.stars.draw(self.screen)

        pygame.display.flip()


if __name__ == '__main__':
    stars = Stars()
    stars.run_stars()