# random appearance with animation
import random
import pygame, sys, os
from pygame import *
from pygame.font import Font
from pygame.sprite import *
from pygame.locals import *

# need for making .exe later
def resource_path(relative_path):
    try:
        # PyInstaller creates a temp folder and stores files in sys._MEIPASS/resource
        base_path = os.path.join(sys._MEIPASS, "resource")
    except AttributeError:
        # In development, use the resource directory
        base_path = os.path.abspath(".\\resource")
    return os.path.join(base_path, relative_path)

# Resource file paths
HIT_SOUND_PATH = resource_path('hit.wav')
BACKGROUND_MUSIC_PATH = resource_path('phonk-execution-chosic.com.mp3')
BACKGROUND_IMAGE_PATH = resource_path("bg.png")
MOLE_ABSENT_PATH = resource_path("molehole.png")
MOLE_ALIVE_PATH = resource_path("molealive.png")
MOLE_DEAD_PATH = resource_path("moledead.png")
HAMMER_IMAGE_PATH = resource_path("hammer.png")
SPACESHIP_IMAGE_PATH = resource_path("spaceship.png")

# Colors we want to use
pink = (255,157,195)
white = (255,255,255)
black = (0, 0, 0)
lightblue = (30,144,255)
darkblue = (0,0,139)
red = (255,0,0)

# Sounds we want to use
pygame.mixer.init()
hitsound = pygame.mixer.Sound(HIT_SOUND_PATH)
background_music = pygame.mixer.Sound(BACKGROUND_MUSIC_PATH)
background_music.play(-1)  # Play the music in a loop
background_music.set_volume(0.25)  # Set the volume to 25%

# set up the display
pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Whack a Mole!")
# Load and set the background image
background_image = pygame.image.load(BACKGROUND_IMAGE_PATH).convert()
background_image = pygame.transform.scale(background_image, (700, 700))
screen.blit(background_image, (0, 0))

moleabsent = image.load(MOLE_ABSENT_PATH).convert_alpha()
molealive = image.load(MOLE_ALIVE_PATH).convert_alpha()
moledead = image.load(MOLE_DEAD_PATH).convert_alpha()

# Mole class
class Mole(Sprite):
    def __init__(self, x, y):
        Sprite.__init__(self)
        self.image = moleabsent
        self.rect = self.image.get_rect().move(x,y)
        self.x = x
        self.y = y
        self.status = 'absent'

# for timing
framerate = 1000  # you can modify to adjust speed of animation, 1 second = 1000 milliseconds
TIMEREVENT = pygame.USEREVENT + 1
pygame.time.set_timer(TIMEREVENT, framerate)

# create our moles
moles = [[None for _ in range(5)] for _ in range(5)]
x = 100
y = 100
for i in range(5):
    for j in range(5):
        moles[i][j] = Mole(x,y)
        x += 100
    x = 100
    y += 100

# create some fonts
headerfont = Font('freesansbold.ttf', 48)
buttonfont = pygame.font.SysFont('Corbel',32)
buttonfont.set_bold(True)

# create some text
headerText = headerfont.render("Whack 'A Mole!", True, black, white)
headerRect = headerText.get_rect()
headerRect.center = (350,50)
pygame.draw.rect(screen,black,headerRect)
screen.blit(headerText, headerRect)

# create text and info for our quit button
quitButtonText = buttonfont.render(" Quit ", True, black, pink)
quitButtonRect = quitButtonText.get_rect()
quitButtonx = 200
quitButtony = 600
quitButtonwidth = quitButtonRect.width
quitButtonheight = quitButtonRect.height
quitButtonRect.topleft = (quitButtonx,quitButtony)
pygame.draw.rect(screen,white,quitButtonRect)
screen.blit(quitButtonText, quitButtonRect)

# create text and info for our start button
startButtonText = buttonfont.render(" Start ", True, white, black)
startButtonRect = startButtonText.get_rect()
startButtonx = 400
startButtony = 600
startButtonwidth = startButtonRect.width
startButtonheight = startButtonRect.height
startButtonRect.topleft = (startButtonx,startButtony)
pygame.draw.rect(screen,black,startButtonRect)
screen.blit(startButtonText, startButtonRect)

allmoles = Group(moles)
allmoles.draw(screen)
gameStarted = False
points = 0
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        
        # find mouse position
        mousePos = pygame.mouse.get_pos()
        mousex = mousePos[0]
        mousey = mousePos[1]

        if event.type == TIMEREVENT:
            # this means our timer went off!
            # randomly set moles to be up or down
            if gameStarted:
                for i in range(5):
                    for j in range(5):
                        # if mole was absent, randomly makeit alive
                        aliveodds = 20
                        absentodds = 3
                        if moles[i][j].status == 'absent':
                            r = random.randint(1,aliveodds)
                            if r == 1:
                                moles[i][j].status = 'alive'
                                moles[i][j].image = molealive
                        # if alive, randomly make it absent
                        elif moles[i][j].status == 'alive':
                            r = random.randint(1, absentodds)
                            if r == 1:
                                moles[i][j].status = 'absent'
                                moles[i][j].image = moleabsent
                        # if dead, check if 2 seconds have passed to make it absent
                        elif moles[i][j].status == 'dead':
                            if pygame.time.get_ticks() - moles[i][j].dead_time >= 2000:  # 2000 ms = 2 seconds
                                moles[i][j].status = 'absent'
                                moles[i][j].image = moleabsent

                        # check if mole is hit by hammer
        if gameStarted and event.type == pygame.MOUSEBUTTONDOWN:
            for i in range(5):
                for j in range(5):
                    if moles[i][j].status == 'alive':
                        if moles[i][j].x <= mousex <= moles[i][j].x+moles[i][j].rect.width and \
                            moles[i][j].y <= mousey <= moles[i][j].y+moles[i][j].rect.height:
                            moles[i][j].status = 'dead'
                            moles[i][j].image = moledead
                            moles[i][j].dead_time = pygame.time.get_ticks()  # record the time when the mole was hit
                            hitsound.play()
                            points += 1


        # find mouse position
        mousePos = pygame.mouse.get_pos()
        mousex = mousePos[0]
        mousey = mousePos[1]
        # print(mousex,mousey)

        if event.type == pygame.MOUSEBUTTONDOWN:
            # was the quit rectangle clicked?
            if not gameStarted and mousex >= quitButtonx and mousex <= quitButtonx + quitButtonwidth and \
                    mousey >= quitButtony and mousey <= quitButtony + quitButtonheight:
                pygame.quit()
                sys.exit()
            if not gameStarted and mousex >= startButtonx and mousex <= startButtonx + startButtonwidth and \
                mousey >= startButtony and mousey <= startButtony + startButtonheight:
                gameStarted = True
                pygame.mouse.set_visible(False)
                cursor_image = pygame.image.load(HAMMER_IMAGE_PATH)
                cursor_image = pygame.transform.scale(cursor_image, (cursor_image.get_width() // 2, cursor_image.get_height() // 2))
                cursor_rect = cursor_image.get_rect()
                # cursor_rect.x, cursor_rect.y = pygame.mouse.get_pos()
            #go back to home page
            if gameStarted and mousex >= quitButtonx and mousex <= quitButtonx + quitButtonwidth and \
                    mousey >= quitButtony and mousey <= quitButtony + quitButtonheight:
                gameStarted = False
                pygame.mouse.set_visible(True)
                for i in range(5):
                    for j in range(5):
                        moles[i][j].status = 'absent'
                        moles[i][j].image = moleabsent

        # paint the background
        screen.blit(background_image, (0, 0))

        # draw the moles
        if gameStarted:
            allmoles.draw(screen)
        else:
            spaceship_image = pygame.image.load(SPACESHIP_IMAGE_PATH).convert_alpha()
            spaceship_image = pygame.transform.scale(spaceship_image, (700, 700))
            spaceship_rect = spaceship_image.get_rect(center=(350, 350))
            screen.blit(spaceship_image, spaceship_rect)

        if gameStarted:
            if mousex >= quitButtonx and mousex <= quitButtonx + quitButtonwidth and \
                    mousey >= quitButtony and mousey <= quitButtony + quitButtonheight:
                quitButtonText = buttonfont.render(" Quit ", True, white, red)
                pygame.mouse.set_visible(True)
            else:
                cursor_rect.center = pygame.mouse.get_pos()
                screen.blit(cursor_image, cursor_rect)
                quitButtonText = buttonfont.render(" Quit ", True, black, white)
                pygame.mouse.set_visible(False)
            screen.blit(quitButtonText, quitButtonRect)
        else:
            # if hovering on a button, change its color
            if mousex >= quitButtonx and mousex <= quitButtonx + quitButtonwidth and \
                    mousey >= quitButtony and mousey <= quitButtony + quitButtonheight:
                quitButtonText = buttonfont.render(" Quit ", True, white, red)
            else:
                quitButtonText = buttonfont.render(" Quit ", True, black, white)

            # draw the quit button text
            screen.blit(quitButtonText, quitButtonRect)

            if mousex >= startButtonx and mousex <= startButtonx + startButtonwidth and \
                    mousey >= startButtony and mousey <= startButtony + startButtonheight:
                startButtonText = buttonfont.render(" Start ", True, white, red)
            else:
                startButtonText = buttonfont.render(" Start ", True, black, white)

            # draw the start button text
            screen.blit(quitButtonText, quitButtonRect)
            screen.blit(startButtonText, startButtonRect)
        if gameStarted:
            pointsText = "Points: " + str(points)
            pointsSurface = headerfont.render(pointsText, True, black, white)
            pointsRect = pointsSurface.get_rect(center=(350, 50))  # Adjusted position to avoid overlap
            pygame.draw.rect(screen, black, pointsRect)
            screen.blit(pointsSurface, pointsRect)
        else:
            # draw the header
            pygame.draw.rect(screen, white, headerRect)
            screen.blit(headerText, headerRect)

        #update the display
        pygame.display.update()