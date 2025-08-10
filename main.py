import pygame, sys

from interface import Button
from Battle_scene import Battle_drawing
from Battle_scene import Skills_drawing

pygame.init()
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock()

frame_rate = 60
image = pygame.image.load('Prueba.png').convert_alpha()

centerpos_x= 1280/2
centerpos_y= 720/2

turn = 1

def main_menu():

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            Battle_button.action_management(event)
        
        screen.fill("Black")

        Battle_button.draw(screen)

        #Here comes the game

        #interface.interface_load(screen)



        pygame.display.flip()

        clock.tick(frame_rate)


def battle_scene():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            Back_button.action_management(event)
            Atk_button.action_management(event)
            Itm_button.action_management(event)
            Talk_button.action_management(event)


        screen.fill("White")

        image_rect = image.get_rect()

        screen.blit(image,image_rect)

        Back_button.draw(screen)
        Atk_button.draw(screen)
        Itm_button.draw(screen)
        Talk_button.draw(screen)

        Battle_drawing(screen)


        pygame.display.flip()
        clock.tick(frame_rate)


def atk_menu():
    
    sk1,sk2,sk3 = Skills_drawing(screen,turn,skill_execution)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            Return_button.action_management(event)
            sk1.action_management(event)
            sk2.action_management(event)
            sk3.action_management(event)

        image_rect = image.get_rect()
        screen.blit(image,image_rect)

        #MUST draw the battle scene AGAIN
        

        sk1.draw(screen)
        sk2.draw(screen)
        sk3.draw(screen)

        Return_button.draw(screen)

        Battle_drawing(screen)

        pygame.display.flip()
        clock.tick(frame_rate)


def itm_menu():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            Return_button.action_management(event)

        image_rect = image.get_rect()
        screen.blit(image,image_rect)

        #MUST draw the battle scene AGAIN

        Return_button.draw(screen)

        Battle_drawing(screen)

        pygame.display.flip()
        clock.tick(frame_rate)


def talk_menu():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            Return_button.action_management(event)

        image_rect = image.get_rect()
        screen.blit(image,image_rect)

        #MUST draw the battle scene AGAIN

        Return_button.draw(screen)

        Battle_drawing(screen)

        pygame.display.flip()
        clock.tick(frame_rate)


def skill_execution():
    print("Turn executed")
    battle_scene()



#Buttons assigments
Battle_button = Button(centerpos_x-170,centerpos_y-50,300,100,'Red','Battle_test',battle_scene)
Back_button = Button(420,600,300,100,'Blue','Back',main_menu)
Atk_button = Button(90,470,300,100,'Red','Attack',atk_menu)
Itm_button = Button(420,470,300,100,'Green','Item',itm_menu)
Talk_button = Button(90,600,300,100,'Yellow','Talk',talk_menu)
Return_button = Button(420,600,300,100,'Red','Back',battle_scene)

main_menu()
