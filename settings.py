class Settings:

    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_colour = (132, 202, 231)

        # Ship Settings
        self.ship_bg_colour = (0, 0, 0)
        self.ship_limit = 3

        # Bullet settings
        self.bullet_width = 1500
        self.bullet_height = 15
        self.bullet_colour = (250, 0, 0)

        #alien settings
        self.fleet_drop_speed = 20
        self.alien_speed = 2
        self.speedup_scale = 1.1
        self.score_scale = 1.5
        #self.bullets_allowed = 3
        self.initialize_dynamic_settings()


    def initialize_dynamic_settings(self):
        '''initialize settings that change throughout the game'''
        self.ship_speed = 1.5
        self.bullet_speed = 2.5
        self.alien_speed = 2
        self.alien_points = 50
        self.bullets_allowed = 3
        #fleet direction of 1 represents right movement and -1 left
        self.fleet_direction = 1

    def increase_speed(self):
        '''increase speed settings and alien point value'''
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale

        self.alien_points = int(self.alien_points * self.score_scale)


    def initialize_medium_settings(self):
        #self.ship_speed = 1.5
        #self.bullet_speed = 2.5
        #self.fleet_direction = 1
        self.alien_speed = self.alien_speed * 1.25
        self.bullets_allowed = self.bullets_allowed - 1
        self.alien_points = int(self.alien_points * 1.25)

    
    def initialize_hard_settings(self):
        #self.ship_speed = 1.5
        #self.bullet_speed = 2.5
        #self.fleet_direction = 1
        self.alien_speed = self.alien_speed * 1.5
        self.bullets_allowed = self.bullets_allowed - 2
        self.alien_points = int(self.alien_points * 1.5)
