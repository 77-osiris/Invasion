class GameStats:
    '''Track statistics for Alien Invasion'''

    def __init__(self, game):
        '''Initialise statistics'''
        self.settings = game.settings
        self.reset_stats()
        self.high_score = 0
        self.get_high_score()

    def reset_stats(self):
        '''Initalise statistics that can change during the game.'''
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    def get_high_score(self):
        try:
            with open ("high_score.txt", "r") as f:
                self.high_score = int(f.readline())
        except (FileNotFoundError, ValueError):
            self.high_score = 0

    def store_high_score(self):
        high_score_str = str(self.high_score)
        with open ("high_score.txt", "w") as f:
            f.write(high_score_str)
