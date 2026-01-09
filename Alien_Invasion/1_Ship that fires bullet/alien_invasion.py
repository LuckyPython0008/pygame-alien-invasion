# Making games is ideal way to having fun while learning a language . it's deeply satisfying to play a game  you wrote , and writing a simple game will help you comprehend how professionals develop games

# In this chapter, you’ll set up Pygame, and then create a rocket ship that moves right and left and fires bullets in response to player input. In the next two chapters, you’ll create a fleet of aliens to destroy, and then continue to refine the game by setting limits on the number of ships you can use and adding a scoreboard.

# Experiment with different values and settings to better understand how to refine interactions in your games.

# For the first development phase, we’ll make a ship that can move right and left and fires bullets when the player presses the spacebar. After setting up this behavior, we can create the aliens and refine the gameplay.

# Install pygame
# pip install pygame



# import sys
# We’ll use tools in the sys module to exit the game when the player quits.

# The pygame module contains the functionality we need to make a game
# import pygame


# Let’s implement a scoring system to track the game’s score in real time and display the high score, level, and number of ships remaining.
import sys
import pygame
from settings import Settings
from ship import Ship
from alien import Alien
from time import sleep
from game_stats import GameStats
from bullet import Bullet
from button import Button

# Import scoreboard
from scoreboard import Scoreboard

class AlienInvasion:
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien invasion")

        # Create an instance to store game statistics
        # and create a scoreboard

        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.ship = Ship(self)

        self.bullets = pygame.sprite.Group()

        self.aliens = pygame.sprite.Group()
        self._create_fleet()
        self.play_button = Button(self, "Play")


    def run_game(self):     
        while True:

            self._check_events() 
            if self.stats.game_active:
                self.ship.update()
                self._update_bullet()
                self._update_aliens()
            self._update_screen()

    def _check_events(self): 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_keydown_events(self, event):
            if event.key == pygame.K_RIGHT:
                self.ship.moving_right = True
            elif event.key == pygame.K_LEFT:
                self.ship.moving_left = True
            elif event.key == pygame.K_q:
                sys.exit()
            elif event.key == pygame.K_p and not self.stats.game_active:
                self._start_game()
                # Either do this or write this down in _start_game()
                """self.settings.initialize_dynamic_settings()"""
            elif event.key == pygame.K_SPACE:
                self._fire_bullet()

    def _check_play_button(self, mouse_pos):
        """To start new game as user presses play"""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.stats.game_active:
            self.settings.initialize_dynamic_settings()
            self._start_game()

    def _start_game(self):
        
        # Return into the same speed after p pressed after defeated
        self.settings.initialize_dynamic_settings()

        # Reset Game Stats
        self.stats.reset_stats()
        self.stats.game_active = True
        self.sb.prep_score()
        
        # If a fleet is destroyed, we increment the value of stats.level and call prep_level() to make sure the new level displays correctly.
        self.sb.prep_level()
    
        # To show the player how many ships they have to start with, we call prep_ships() when a new game starts. We do this in _check_play_button() in AlienInvasion:
        self.sb.prep_ships()

        # remove remaining bullets or aliens
        self.aliens.empty()
        self.bullets.empty()
        
        # Create a new fleet and center the ship
        self._create_fleet()
        self.ship.center_ship()

        # Remove the mouse from the game screen
        pygame.mouse.set_visible(False)

    def _check_keyup_events(self, event):
            if event.key == pygame.K_RIGHT:
                self.ship.moving_right = False
            elif event.key == pygame.K_LEFT:
                self.ship.moving_left = False

    def _fire_bullet(self):
        """Create new bullets and add it to the bullets group"""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _create_fleet(self):
        alien = Alien(self)
        
        alien_width, alien_height = alien.rect.size

        avaliable_space_x = self.settings.screen_width - (2 * alien_width)
        number_alien_x = avaliable_space_x // (2 * alien_width)

        ship_height = self.ship.rect.height

        avaliable_space_y = (self.settings.screen_height - (1* alien_height) - ship_height)
        number_rows  = avaliable_space_y // (2*alien_height) 
        for row_number in range(number_rows):
            for alien_number in range(number_alien_x):
                self._create_alien(alien_number, row_number)


    def _create_alien(self, alien_number, row_number):
            alien = Alien(self)
            alien_width, alien_height = alien.rect.size
            alien.x = alien_width + 2 * alien_width * alien_number

            alien.rect.x = alien.x
            alien.rect.y = alien.rect.height + 2 * alien.rect.height * row_number
            self.aliens.add(alien)

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()  
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.aliens.draw(self.screen)

        # Draw the score information
        self.sb.show_score()
        if not self.stats.game_active:
            self.play_button.draw_button()
        pygame.display.flip()

    def _update_bullet(self):
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <=0:
                self._check_bullet_alien_collisions()
                self.bullets.remove(bullet)

    def _check_bullet_alien_collisions(self):
        
        # Remove any bullets and aliens that have collided
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)

        # When a bullet hits an alien, Pygame returns a collisions dictionary. We check whether the dictionary exists, and if it does, the alien’s value is added to the score. We then call prep_score() to create a new image for the updated score.
        # if two bullets collide with aliens during the same pass through the loop or if we make an extra-wide bullet to hit multiple aliens, the player will only receive points for hitting one of the aliens.
        # any bullet that collides with an alien becomes a key in the collisions dictionary. The value associated with each bullet is a list of aliens it has collided with.
        if collisions:
            """self.stats.score += self.settings.alien_points
            """
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()

            # If the current score is greater, we update the value of high_score and call prep_high_score() to update the high score’s image.
            # We need to call check_high_score() each time an alien is hit after updating the score in _check_bullet_alien_collisions()
            self.sb.check_high_score()

        if not self.aliens:
            # Destroy existing bullets and create new fleet
            self.bullets.empty()
            self._create_fleet()

            # We increase the game’s tempo by calling increase_speed() in _check _bullet_alien_collisions() when the last alien in a fleet has been shot down
            self.settings.increase_speed()

            # Increase level
            self.stats.level += 1
            self.sb.prep_level()

    def _update_aliens(self):
        # update the position of all the aliens in the fleet
        self._check_fleet_edges()
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()

        self._check_aliens_bottom()
        

    def _ship_hit(self):
        """Respond to the ship being hit by an alien"""
        self.stats.ships_left -=1
        self.sb.prep_ships()
        
        if self.stats.ships_left <= 0:
            self.aliens.empty()
            self.bullets.empty()
            self._create_fleet()
            self.ship.center_ship()

            self.stats.game_active = False
            pygame.mouse.set_visible(True)
        else:   
            self.aliens.empty()
            self.bullets.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)


    def _check_aliens_bottom(self):
        screen_rect = self.screen.get_rect()
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= screen_rect.bottom:
                self._ship_hit()
                break

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break
    
    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        
        self.settings.fleet_direction *= -1
if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()