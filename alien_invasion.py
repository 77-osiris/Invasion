import pygame
import sys
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from time import sleep
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard

pygame.init()

class Game:
    '''Overall class to manage game assets and behaviour'''

    def __init__(self):
        '''Overall class to manage game assets and behaviour'''
        self.settings = Settings()
        self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        self.clock = pygame.time.Clock()
        

        self.stats = GameStats(self)
        self.ship = Ship(self)

        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        pygame.display.set_caption("Alien Invasion")

        self.sb = Scoreboard(self)

        # Start Alien Invasion in an active state
        self.game_active = False
        self.play_button = Button(self, "Play")

        self.easy_button = Button(self, "Easy")
        self.medium_button = Button(self, "Medium")
        self.hard_button = Button(self, "Hard")



    def run_game(self):
        '''Start the main game loop'''
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                self._check_bullet_alien_collisions()
            else:
                self.game_active = False
            
            self._update_screen()
            self.clock.tick(240)
        

    def _check_events(self):
        '''Event listener'''
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                #self._check_play_button(mouse_pos)
                self._check_difficulty_button(mouse_pos)


    #'''Start  a new game when the player clicks Play'''
    '''def _check_play_button(self, mouse_pos):
        
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            # Reset the game settings
            self.settings.initialize_dynamic_settings()
            self._start_game()'''

    
    def _check_difficulty_button(self, mouse_pos):
        ''' Set the starting difficulty of the game'''
        easy_clicked = self.easy_button.rect.collidepoint(mouse_pos)
        medium_clicked = self.medium_button.rect.collidepoint(mouse_pos)
        hard_clicked = self.hard_button.rect.collidepoint(mouse_pos)
        if easy_clicked and not self.game_active:
            #Set the difficulty to easy
            self.settings.initialize_dynamic_settings()
            self._start_game()
        elif medium_clicked and not self.game_active:
            # set the difficulty to medium
            self.settings.initialize_medium_settings()
            self._start_game()
        elif hard_clicked and not self.game_active:
            self.settings.initialize_hard_settings()
            self._start_game()

            


    def _start_game(self):
        self.stats.reset_stats()
        self.game_active = True
        self.sb.prep_score()
        self.sb.prep_level()
        self.sb.prep_ships()

        #Get ride of any remaining bullets and aliens
        self.bullets.empty()
        self.aliens.empty()

        '''Create a new fleet and center the ship'''
        self._create_fleet()
        self.ship.center_ship()
        pygame.mouse.set_visible(False)


    def _check_keydown_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_p:
            self._start_game()


    def _check_keyup_events(self, event):
        '''Response to keyreleases'''
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False


    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)


    def _update_bullets(self):
        self.bullets.update()

        # Get rid of bullets that have dissapeared 
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)


    def _check_bullet_alien_collisions(self):
        '''respond to alien bullet collisions'''
        # remove any alients and bullets that have collided
        collisions = pygame.sprite.groupcollide(self.bullets,
                                                self.aliens,
                                                True,
                                                True)
        
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)   
            self.sb.prep_score()
            self.sb.check_high_score()
       
        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            #increase speed on new iteration
            self.settings.increase_speed()

            # Increment the level 
            self.stats.level += 1
            self.sb.prep_level()


    def _create_fleet(self):
        '''Create a fleet of aliens''' 
        #make an alien and keep adding aliens until there's no room left
        # spacing between aliens is one alien width and one alien height
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 10 * alien_height):
            while current_x < (self.settings.screen_width - 4 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width

            #finished a row; reset x value and increment y value
            current_x = alien_width
            current_y += 2 * alien_height    
    

    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)


    def _check_fleet_edges(self):
        '''respond appropriately if any aliens have reach an edge'''
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break


    def _change_fleet_direction(self):
        '''drop the entire fleet and change the fleet's direction'''
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1


    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()

        # look for alien-ship collisions
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            print("Ship Hit!!")
            self._ship_hit()

        # Look for aliens hitting the bottom of the screen
        self._check_aliens_bottom()


    def _ship_hit(self):
        '''Respond to the ship being hit by an alien'''
        if self.stats.ships_left > 0:
            # Decrement ships left
            self.stats.ships_left -= 1
            self.sb.prep_ships()

            #get rid of any remaining ships and aliens
            self.bullets.empty()
            self.aliens.empty()

            #create a new fleet and center the ship
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)


    def _check_aliens_bottom(self):
        '''Check if any aliens have reached the bottom of the screen'''
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                # Treat this the same way as if the ship got hit
                print("The aliens reached Earth!")
                self._ship_hit()
                break


    def _update_screen(self):
        '''update images on screen and flip to new screen'''
        self.screen.fill(self.settings.bg_colour)

        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
             
        self.ship.blitme()
        self.aliens.draw(self.screen)

        # Draw the score information
        self.sb.show_score()

        '''Draw the play button if game is inactive'''
        if not self.game_active:
            #self.play_button.draw_button()
            self.easy_button.draw_easy_button()
            self.medium_button.draw_medium_button()
            self.hard_button.draw_hard_button()


        pygame.display.flip()


if __name__ == '__main__':
    print(globals())
    game = Game()
    game.run_game()

