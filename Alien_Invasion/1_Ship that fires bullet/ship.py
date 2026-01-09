# We have made a different module for ship  
# To draw the player’s ship on the screen, we’ll load an image and then use the Pygame blit() method to draw the image
# You can use almost any type of image file in your game, but it’s easiest when you use a bitmap (.bmp) file because Pygame loads bitmaps by default.
# Your games will look best if the image’s background color matches your game’s background color.


import pygame

# USING THIS TO DISPLAY THE NUMBER OF SHIPS USER LEFT AFTER EACH HIT FROM ALIENS

# Here we imported sprite and super init()
from pygame.sprite import Sprite

class Ship(Sprite):
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Initialize the ship and its starting position"""
        super().__init__()
        self.screen = ai_game.screen

        # We create a settings attribute for Ship, so we can use it in update()
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()
        self.normalimage = pygame.image.load('Images/ship.png')
        # Resizing the image, as it was big..
        self.image = pygame.transform.scale(self.normalimage, (100,100))
        
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom

        self.x = float(self.rect.x)
    
        # Movement flags
        self.moving_left = False 
        self.moving_right = False 

    def update(self):

        if self.moving_right and self.rect.right <self.screen_rect.right:
            self.x += self.settings.ship_speed
        
        # Same goes for left
        if self.moving_left and self.rect.left > self.screen_rect.left:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x

    # to call in after ship hit
    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)







