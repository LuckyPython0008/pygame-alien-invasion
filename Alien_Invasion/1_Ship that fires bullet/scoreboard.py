# To display the score on the screen, we first create a new class, Scoreboard. For now, this class will just display the current score, but eventually we’ll use it to report the high score, level, and number of ships remaining as well. 


import pygame.font
from pygame.sprite import Group
from ship import Ship

class Scoreboard:
    """A class to report scoring information"""
    def __init__(self, ai_game):
        """initialize scorekeeping attributes"""
        # we begin by importing the pygame.font module. Next, we give __init__() the ai_game parameter so it can access the settings, screen, and stats objects, which it will need to report the values we’re tracking...
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        # font settings for scoring information
        self.text_color = (30,30,30)

        # instantiate a font object
        self.font = pygame.font.SysFont(None, 48)

        # Prepare the initial score image
        # To turn the text to be displayed into an image, we call prep_score()
        self.prep_score()

        # we’ll modify Scoreboard to display the high score.
        # The high score will be displayed separately from the score, so we need a new method, prep_high_score(), to prepare the high score image
        self.prep_high_score()

        # To have Scoreboard display the current level, we call a new method, prep _level(), from __init__()
        self.prep_level()
        
        
        self.normalheart = pygame.image.load('Images/Heart.png')
        self.heart = pygame.transform.scale(self.normalheart, (50,50))
        # We assign the game instance to an attribute, because we’ll need it to create some ships. We call prep_ships() after the call to prep_level()
        self.prep_ships()

    def prep_score(self):
        """Turn the score into a rendered image"""

        # Lets round figure the score as multiples of 10
        # round() tells how many digits u want after decimal, if u want nothing after decimal, you dont put 0 bcox it will return number like 23.0
        # so we put -1 to make sure we get nothing after decimal
        #  However, when you pass a negative number as the second argument, round() will round the value to the nearest 10, 100, 1000, and so on.
        rounded_score = round(self.stats.score, -1)

        # In prep_score(), we turn the numerical value stats.score into a string ☝☝
        # a string formatting directive tells Python to insert commas into numbers when converting a numerical value to a string: for example, to output 1,000,000 instead of 1000000.
        score_str = "{:,}".format(rounded_score)

        # then pass this string to render(), which creates the image
        # To display the score clearly onscreen, we pass the screen’s background color and the text color to render(). 
        self.score_image = self.font.render(score_str, True, self.text_color, self.settings.bg_color)

        # Display the score at the top right of the screen
        # even if the score rises too much, it won't come out of the line it will expand to left side and we create a score_rect  and set its right side 20 px from right and 20 px from top
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_high_score(self):
        """Turn the high score into a rendered image"""

        # We round the high score to the nearest 10 and format it with commas
        high_score = round(self.stats.high_score, -1)
        high_score_str = "{:,}". format(high_score)

        # We then generate an image from the high score
        self.high_score_image = self.font.render(high_score_str, True, self.text_color, self.settings.bg_color)

        #Center the highscore at the top of the screen
        self.high_score_rect = self.high_score_image.get_rect() 

        # center the high score rect horizontally
        self.high_score_rect.centerx = self.screen_rect.centerx

        # set its top attribute to match the top of the score image
        self.high_score_rect.top = self.score_rect.top

    def check_high_score(self):
        """Check to see if there's a new high score"""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    def prep_level(self):
        """Turn the level into a rendered image"""
        # The prep_level() method creates an image from the value stored in stats.level 
        level_str = str(self.stats.level)
        self.level_image = self.font.render(level_str, True, self.text_color, self.settings.bg_color)

        # Position the level below the score .
        self.level_rect = self.level_image.get_rect()

        # sets the image’s right attribute to match the score’s right attribute
        self.level_rect.right = self.score_rect.right

        # It then sets the top attribute 10 pixels beneath the bottom of the score image to leave space between the score and the level
        self.level_rect.top = self.score_rect.bottom + 10


    def prep_ships(self):
        """Show hearts instead of ships."""
        self.hearts = []

        # For each life left, create a heart rect
        for heart_number in range(self.stats.ships_left):
            heart_rect = self.heart.get_rect()
            heart_rect.x = 10 + heart_number * (heart_rect.width + 5)  # 5px gap
            heart_rect.y = 10
            self.hearts.append(heart_rect)


    def show_score(self):
        """Draw score, levels and ships to the screen"""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        for heart_rect in self.hearts:
            self.screen.blit(self.heart, heart_rect)
