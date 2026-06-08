import pygame 
pygame.init() # initialize all the modules of Pygame such as sounds, images, fonts, etc
pygame.display.set_caption("tô màu đơn giản") # set the title of the game

screen = pygame.display.set_mode((800, 600)) # create a window with the width of 800 pixels and the height of 600 pixels



REGIONS = [ # define name, positions, width, height, color for each rectangle
    {"name": "Vùng 1", "rect": pygame.Rect(50,  50,  150, 150), "color": (255,255,255)}, 
    # create a white rectangle at position (50,50) with width 150 pixels and height 150 pixels, named Vùng 1
    {"name": "Vùng 2", "rect": pygame.Rect(250, 50,  150, 150), "color": (255,255,255)},
    # create a white rectangle at position (250,50) with width 150 pixels and height 150 pixels, named Vùng 2
    {"name": "Vùng 3", "rect": pygame.Rect(450, 50,  150, 150), "color": (255,255,255)},
    # create a white rectangle at position (450,50) with width 150 pixels and height 150 pixels, named Vùng 3
    {"name": "Vùng 4", "rect": pygame.Rect(150, 280, 150, 150), "color": (255,255,255)},
    # create a white rectangle at position (150,280) with width 150 pixels and height 150 pixels, named Vùng 4
    {"name": "Vùng 5", "rect": pygame.Rect(400, 280, 150, 150), "color": (255,255,255)},
    # create a white rectangle at position (400,280) with width 150 pixels and height 150 pixels, named Vùng 5
]
# Origin (0,0) on the top left corner of the window

PALETTE = [(231,76,60),#Alizarin
           (39,174,96),#Emerald
           (52,152,219),#Peter River
           (241,196,15),#Sun Flower
           (155,89,182),#Amethyst
           (230,126,34),#Carrot
]



running = True ## the loop only can run when it's true

while running: ## create a loop update and display continually
    # for event in pygame.event.get(): # update user's activities
    #     if event.type == pygame.QUIT:   # user presses X -> quit the game
    #         running = False # update running to false so the loop will stop
    #     if event.type == pygame.KEYDOWN:  # user presses
    #         print("Bạn vừa nhấn phím:", event.key)

    screen.fill((0,0,0)) # set black theme

    pygame.draw.circle(screen, (0,255,0), (400,300), 50, width = 0)
    pygame.draw.rect(screen, (255,255,255), (400 - 50,  300 - 50,  100, 100), width = 10)
    pygame.display.flip()
pygame.quit()