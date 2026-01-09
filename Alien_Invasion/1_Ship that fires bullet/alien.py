# you’ll learn more about Pygame and about managing a large project
# you'll also learn to detect collisions between game objects, like bullets and aliens
# Detecting collisons helps you define interactions between elements in your games:
# => you can confine a character inside the walls of a maze or pass a ball between two characters
# Use the spacing around the first alien and the overall screen size to determine how many aliens can fit on the screen. We’ll write a loop to create aliens to fill the upper portion of the screen.
# Limit the number of ships the player can use, and end the game when the player has used up the allotted number of ships.
# Placing one alien on the screen is like placing a ship on the screen. Each alien’s behavior is controlled by a class called Alien, which we’ll structure like the Ship class.


import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen

        # We create a settings parameter in __init__() so we can access the alien’s speed in update().
        self.settings = ai_game.settings
        
        self.normalimage = pygame.image.load('Images/enemy.png')
        self.image = pygame.transform.scale(self.normalimage, (70,70))
        self.rect = self.image.get_rect()

        # We initially place each alien near the top-left corner of the screen; we add a space to the left of it that’s equal to the alien’s width and a space above it equal to its height (As an alien ship was born, it was born in origin top left, so we make its rect to paste it's image by sparing same space top and left of the screen as it's height and width)
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # We are mainly concerened about the horizental speed of the ship , so we will track each alien's ship precisely 
        self.x = float(self.rect.x)

        # This alien class doesn't need a method for drawing it to the screen; instead we'll use a pygame group method that automatically draws all the elements of a group to the screen


    '''# each time we update the alien's position we move it to the right by the amount stored in the alien_speed
    def update(self):

        # we track the alien's exact position with the self.x attribute, which holds the decimal values
        self.x += self.settings.alien_speed

        # we use the value of self.x to update the position of alien's rect
        self.rect.x = self.x'''




# TO CHECK IF THE ALIEN HAS HIT EITHER EDGE *********************************
# We need a method to check whether an alien is at either edge, and we need to modify update() to allow each alien to move in the appropriate direction.
    def check_edges(self):
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <= 0:
            return True
        
        # it's at the left edge if its left value is less than or equal to 0
        
    def update(self):
        # We modify the method update() to allow motion to the left or right by multiplying the alien’s speed by the value of fleet_direction
        '''Move the alien right or left'''

        #  If fleet _direction is 1, the value of alien_speed will be added to the alien’s current position, moving the alien to the right; if fleet_direction is −1, the value will be subtracted from the alien’s position, moving the alien to the left.
        self.x += (self.settings.alien_speed * self.settings.fleet_direction)
        self.rect.x = self.x                            

    


















































