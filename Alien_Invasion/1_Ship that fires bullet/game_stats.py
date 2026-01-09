'''class GameStats:
    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.reset_stats()
        
        # Start alien invasion in an active state
        self.game_active = True
    
    def reset_stats(self):
        self.ships_left = self.settings.ship_limit'''

# ****************************************

'''# we’ll add a Play button that appears before a game begins and reappears when the game ends so the player can play again.
# Let’s start the game in an inactive state and then prompt the player to click a Play button to begin.  
class GameStats:
    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.reset_stats()
        
        # Start alien invasion in an inactive state
        # Now the game should start in an inactive state with no way for the player to start it until we make a Play button.
        self.game_active = False
    
    def reset_stats(self):
        self.ships_left = self.settings.ship_limit'''

# ******************************************************
# The score is a game statistic, so we’ll add a score attribute to GameStats

class GameStats:
    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.reset_stats()
        
        self.game_active = False

        # High Scores, Every player wants to beat a game’s high score, so let’s track and report high scores to give players something to work toward. We’ll store high scores in GameStats:
        # Because the high score should never be reset, we initialize high_score in __init__() rather than in reset_stats().
        self.high_score = 0

    
    def reset_stats(self):
        self.ships_left = self.settings.ship_limit

        # To reset the score each time a new game starts, we initialize score in reset_stats() rather than __init__().
        self.score = 0
        self.level = 1

