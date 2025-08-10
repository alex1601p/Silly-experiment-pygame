import pygame, json
from interface import Button
ally_turn = 1

with open('skills.json','r') as skills_file:
    skills = json.load(skills_file)

pygame.init()

class Sprites:
    def __init__(self,color,x,y,width,height):
        self.rect = pygame.Rect(x,y,width,height)
        self.color = color
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    def sprite_drawing(self,screen_name):
        pygame.draw.rect(screen_name,self.color,self.rect)


#Sprites declarations
ally1 = Sprites('Blue',90,300,100,100)
ally2 = Sprites('Blue',230,300,100,100)
ally3 = Sprites('Blue',370,300,100,100)
ally4 = Sprites('Blue',510,300,100,100)

enemy1 = Sprites('Red',1100,70,100,100)
enemy2 = Sprites('Red',960,70,100,100)
enemy3 = Sprites('Red',820,70,100,100)
enemy4 = Sprites('Red',680,70,100,100)


def turn_selector():
    if(ally_turn==4):
        ally_turn = 1
    else:
        ally_turn += 1
    return ally_turn



def Skills_drawing(screen,ally,activate):
    #Skills declarations
    turn = chr(ally + 48) #48 to obtain the ascii of numbers
    skill1,skill2,skill3 = skills["ally" + turn]

    skill1_button = Button(90,470,300,50,'Red',skill1,activate)
    skill2_button = Button(90,550,300,50,'Red',skill2,activate)
    skill3_button = Button(90,630,300,50,'Red',skill3,activate)

    return skill1_button, skill2_button, skill3_button

    

def Battle_drawing(screen):
    ally1.sprite_drawing(screen)
    ally2.sprite_drawing(screen)
    ally3.sprite_drawing(screen)
    ally4.sprite_drawing(screen)

    enemy1.sprite_drawing(screen)
    enemy2.sprite_drawing(screen)
    enemy3.sprite_drawing(screen)
    enemy4.sprite_drawing(screen)

