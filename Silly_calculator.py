import pygame, sys
from interface import *
from Numbers_buttons import *
from Calc_manager import *


pygame.init()
WINDOW_HEIGHT = 1280
WINDOW_WIDTH = 720

screen = pygame.display.set_mode((WINDOW_HEIGHT,WINDOW_WIDTH))
clock = pygame.time.Clock()

frame_rate = 60

Test = Display_text(300,200,"Hola",'Red')



def calculator_display(screen):
    image = pygame.image.load('Calculator_display.png').convert_alpha()
    image_rect = image.get_rect()
    screen.blit(image,image_rect)





while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            button_pressed = event_activation(event)
            number = calculator_manager(button_pressed,screen)
            
    number_display = Display_text(300,200,str(number),'Red')
    
            
            
    number_display.draw_text(screen)
    calculator_display(screen)
    buttons_draw(screen)
    

    pygame.display.flip()
    clock.tick(frame_rate)
