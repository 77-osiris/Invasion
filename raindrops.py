#rain.py
import pygame
import sys
from settings import Settings
from raindrop import Raindrop
from random import randint

class Raindrops:
    '''Overall class to manage rain program'''

    def __init__(self):
        '''Overall class to manage programs assets and behaviours'''
        self.settings = Settings()
        self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        self.settings.screen_width, self.settings.screen_height = self.screen.get_rect().size
        self.clock = pygame.time.Clock()
        self.raindrops = pygame.sprite.Group()
        #self.occupied_positions = set()
        self._create_rain_grid()

    def run_rain(self):
        '''rain the program'''
        while True:
            self._check_events()
            self._update_rain()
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

    def _create_rain_grid(self):
        '''Create the rain grid'''
        rain = Raindrop(self)
        rain_width, rain_height = rain.rect.size

        current_x, current_y = rain_width, rain_height
        while current_y < (self.settings.screen_height - 2 * rain_height):
            while current_x < (self.settings.screen_width - 2 * rain_width):
                rand_num = randint(1, 10)
                self._create_rain(current_x, current_y)
                current_x += rand_num * rain_width
            
            rand_num2 = randint(1, 10)
            current_x = rain_width
            current_y += rand_num2 * rain_height

    def _create_rain(self, x_position, y_position):
        '''pos = (x_position, y_position)
        if pos in self.occupied_positions:
            return
        '''
        new_rain = Raindrop(self)
        new_rain.x = x_position
        new_rain.rect.x = x_position
        new_rain.rect.y = y_position
        

        self.raindrops.add(new_rain)
        #self.occupied_positions.add(pos)

        

    def _check_rain_edge(self):
        '''respond appropriately if rain go past the edge'''
        for rain in self.raindrops.sprites():
            if rain.check_edges():
                self._extend_rainfall()
                break

    def _extend_rainfall(self):
        '''make a new row of rain once the previous rain hits the bottom edge'''
        extended_rain = Raindrop(self)
        rain_width, rain_height = extended_rain.rect.size

        x_position = rain_width
        y_position = rain_height

        while x_position < (self.settings.screen_width - rain_width):
            rand1 = randint(1, 10)
            x_position += rand1 * rain_width
            self._create_rain(x_position, y_position)


    def _update_rain(self):
        self.raindrops.update()
        self._check_rain_edge()


    def _update_screen(self):
        self.screen.fill(self.settings.bg_colour)
        self.raindrops.draw(self.screen)

        pygame.display.flip()


if __name__ == '__main__':
    rain = Raindrops()
    rain.run_rain()