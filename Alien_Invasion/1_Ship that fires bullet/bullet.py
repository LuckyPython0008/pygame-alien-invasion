# This is the file to make the bullet

import pygame
from pygame.sprite import Sprite

# The Bullet class inherits from Sprite, which we import from the pygame.sprite module. When you use sprites, you can group related elements in your game and act on all the grouped elements at once.

class Bullet(Sprite):    
    """A class to manage the bullets fired from the ship"""
    def __init__(self, ai_game):
        """Create the bullet at the ship's current place"""

        # To create a bullet instance, __init__() needs the current instance of AlienInvasion, and we call super() to inherit properly from Sprite. We also set attributes for the screen and settings objects, and for the bullet’s color
        
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        # Create a bullet rect at (0,0) and then set correct position
        # Bullet isnt based on image so we have to make it from scratch from pygame.Rect
        # This class requires the x and y coordinates of top left corners of the rect including height and width of the rect
        self.rect = pygame.Rect(0,0, self.settings.bullet_width, self.settings.bullet_height)

        # We set the bullet's midtop attribute to match the ship's midtop attribute (not the screen rect midtop). this will make the bullet emerge from the top of the ship  
        self.rect.midtop = ai_game.ship.rect.midtop

        # Store the bullet's position as a decimal value 
        # We store a decimal value for the bullet’s y-coordinate so we can make fine adjustments to the bullet’s speed
        self.y = float(self.rect.y)


    def update(self):
        """Make the bullet up the screen"""
        # Update the decimal position of the bullet
        # We will reduce the position of y coordinate by speed of bullet (in settings) and make it seems moving like it was shooted from the ship
        self.y -= self.settings.bullet_speed 
        # UPdate the rect position
        self.rect.y = self.y

    def draw_bullet(self):
        # When we want to draw a bullet, we call draw_bullet(). The draw.rect() function fills the part of the screen defined by the bullet’s rect with the color stored in self.color
        pygame.draw.rect(self.screen, self.color, self.rect)