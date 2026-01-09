# we import the pygame.font module, which lets Pygame render text to the screen.
import pygame.font

class Button:
    # These parameters self, ai_game, msg contain the button's text

    def __init__(self, ai_game, msg):
        """Initialize button attributes"""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Set the dimensions and properties of the button

        # We set the button's dimensions here
        self.width, self.height = 200, 50

        # Colors were assigned to button's rect and its text
        self.button_color = (0,255,0)
        self.text_color = (255,255,255)

        # we prepare a font attribute for rendering text. The None argument tells Pygame to use the default font, and 48 specifies the size of the text.
        self.font = pygame.font.SysFont(None, 48)
        
        # build the button's rect object and center it
        self.rect = pygame.Rect(0,0, self.width, self.height)

        # To center the button on the screen, we create a rect for the button ☝🏿
        # Its center attribute to match that of the screen

        self.rect.center = self.screen_rect.center

        # The button message needs to be prepped only once
        self._prep_msg(msg)
        
    def _prep_msg(self,msg):
        """Turn msg into rendered image and center text on the button"""

        # The call to font.render() turns the text stored in msg into an image, which we then store in self.msg_image
        # The font.render() method also takes a Boolean value to turn antialiasing on or off (antialiasing makes the edges of the text smoother
        # If you don’t include a background color, Pygame will try to render the font with a transparent background
        self.msg_image = self.font.render(msg, True, self.text_color, self.button_color)

        #we center the text image on the button by creating a rect from the image and setting its center attribute to match that of the button.
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        # Draw blank button and then draw message
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

        # We call screen.fill() to draw the rectangular portion of the button. Then we call screen.blit() to draw the text image to the screen, passing it an image and the rect object associated with the image. This completes the Button class.