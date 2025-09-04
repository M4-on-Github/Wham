# STARTER
from pygame import *
from pygame.font import Font
from pygame.sprite import *
import pygame, sys, os
from pygame.locals import *
import random

# need for making .exe later
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Mole class
class Mole(Sprite):
    def __init__(self, x, y):
        Sprite.__init__(self)
        self.image = image.load(resource_path("molehole.png")).convert_alpha()
        self.rect = self.image.get_rect().move(x,y)

# Colors we want to use
pink = (255,157,195)
white = (255,255,255)
black = (0, 0, 0)
lightblue = (30,144,255)
darkblue = (0,0,139)
red = (255,0,0)
colors = [pink, lightblue, white, red, darkblue, black]

# set up the display
pygame.init()
screen = pygame.display.set_mode((700,700))
pygame.display.set_caption("Don't Whack a Moe!")
icon = pygame.image.load(resource_path("molehole.png"))
icon = pygame.transform.smoothscale(icon, (32, 32))  # Resize for better appearance
pygame.display.set_icon(icon)
# pygame.event.set_grab(True) #bound mouse to game screen

# Create a bevel-like effect for the screen border
border_color = darkblue
inner_color = lightblue
border_width = 10

# Draw the outer border
pygame.draw.rect(screen, border_color, screen.get_rect(), border_width)

# Draw the inner border
inner_rect = screen.get_rect().inflate(-2 * border_width, -2 * border_width)
pygame.draw.rect(screen, inner_color, inner_rect, border_width)
screen.fill(pink)

# create our moles
moles = []
positions = []

while len(positions) < 25:
    x = random.randint(50, 550)
    y = random.randint(50, 550)
    too_close = any(abs(x - px) < 80 and abs(y - py) < 80 for px, py in positions)
    if not too_close:
        positions.append((x, y))

for pos in positions:
    moles.append(Mole(pos[0], pos[1]))

# create some fonts
headerfont = pygame.font.SysFont('Comic Sans MS', 48)
headerfont.set_bold(True)
buttonfont = pygame.font.SysFont('Comic Sans MS', 32)
buttonfont.set_bold(True)

# create some text
headerText = headerfont.render("Don't Whack Moe!", True, white, black)
headerRect = headerText.get_rect()
headerRect.center = (350,50)
pygame.draw.rect(screen,pink,headerRect)
screen.blit(headerText, headerRect)

# create text and info for our quit button
quitButtonText = buttonfont.render(" Quit ", True, white, black)
quitButtonRect = quitButtonText.get_rect()
quitButtonx = 300
quitButtony = 600
quitButtonwidth = quitButtonRect.width
quitButtonheight = quitButtonRect.height
quitButtonRect.topleft = (quitButtonx,quitButtony)
pygame.draw.rect(screen,white,quitButtonRect)
screen.blit(quitButtonText, quitButtonRect)

allmoles = Group(moles)
allmoles.draw(screen)

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

        # find mouse position
        mousePos = pygame.mouse.get_pos()
        mousex = mousePos[0]
        mousey = mousePos[1]
        # print(mousex,mousey)

        if event.type == pygame.MOUSEBUTTONDOWN:
            # was the quit rectangle clicked?
            if mousex >= quitButtonx and mousex <= quitButtonx + quitButtonwidth and \
                mousey >= quitButtony and mousey <= quitButtony + quitButtonheight:
                pygame.quit()
                sys.exit()

        # paint the background
        # Change the background color every 10 seconds
        current_time = pygame.time.get_ticks()
        color_index = (current_time // 10000) % len(colors)
        screen.fill(colors[color_index])

        # draw the header
        pygame.draw.rect(screen, pink, headerRect)
        screen.blit(headerText, headerRect)

        # draw the moles
        allmoles.draw(screen)

        # if hovering on a button, change its color
        if mousex >= quitButtonx and mousex <= quitButtonx + quitButtonwidth and \
                mousey >= quitButtony and mousey <= quitButtony + quitButtonheight:
            quitButtonText = buttonfont.render(" Quit ", True, red, darkblue)
        else:
            quitButtonText = buttonfont.render(" Quit ", True, white, black)

        # draw the button text
        screen.blit(quitButtonText, quitButtonRect)

        #update the display
        pygame.display.update()