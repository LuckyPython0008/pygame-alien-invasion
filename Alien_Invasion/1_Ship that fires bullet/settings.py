# Each time we introduce new functionality into the game, we’ll typically create some new settings as well. Instead of adding settings throughout the code, let’s write a module called settings that contains a class called Settings to store all these values in one place.

class Settings:

    def __init__(self):
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 700
        self.bg_color = (180, 130, 230)

        # Ship settings
        self.ship_speed = 1
        # Ship settings ( setting the limit of the ship)
        self.ship_limit = 3

        # Bullet settings
        # At the end of the __init__() method, we’ll update settings.py to include the values we’ll need for a new Bullet class

        self.bullet_speed = 1.5
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (120,0,0)
        # These settings create dark gray bullets with a width of 3 pixels and a height of 15 pixels. The bullets will travel slightly slower than the ship.

        # no. of bullets allowed
        self.bullets_allowed = 10

        # FOR MOVING THE ALIEN FLEET
        # Alien settings
        self.alien_speed = 1.0

        # Now we will make the settings that will make the fleet move down and to the left as it hit right side of the screen
        self.fleet_drop_speed = 15

        # fleet right direction represents by 1, left direction represents by -1
        # (using number also makes sense bcox moving right involves the addition to the x corrdinate so fleet direction is 1 which is positive and moving left is moving toward negative direction so -1) 
        self.fleet_direction = 1

        # How Quickly the game speeds up
        # we add a speedup_scale setting to control how quickly the game speeds up

        self.speedup_scale = 1.01

        # How Quickly the value of aliens rise who comes fast as the game reach new level
        # We define a rate at which points increase, which we call score_scale
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game"""
        self.ship_speed = 1.5
        self.bullet_speed = 3.0
        self.alien_speed = 1.0

        # Fleet direction of 1 represents right; -1 represents left
        self.fleet_direction = 1

        #  We don’t need to increase the value of fleet_drop_speed, because when the aliens move faster across the screen, they’ll also come down the screen faster. 


        # Scoring********
        self.alien_points = 50
        # We’ll increase each alien’s point value as the game progresses. To make sure this point value is reset each time a new game starts, we set the value in initialize_dynamic_settings().

    def increase_speed(self):
        # To increase the speeds of the ship, bullets, and aliens each time the player reaches a new level
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        # To increase the speed of these game elements, we multiply each speed setting by the value of speedup_scale.

        # AS THE VALUE OF ALIENS RISE WHEN THEY COME FAST
        # Now when we increase the game’s speed, we also increase the point value of each hit
        self.alien_points = int(self.alien_points * self.score_scale)

        # To see the value of each alien's wave per alien,  one can print for it
        """print(self.alien_points)"""






















