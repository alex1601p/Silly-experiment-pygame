import pygame
import sys

pygame.init()

font = pygame.font.Font(None,48)


class Button:
    def __init__(self,x,y,width,height,color,text,action):
        self.rect = pygame.Rect(x,y,width,height)
        self.color = color
        self.text = text
        self.action = action
    def draw(self,screen_name):
        pygame.draw.rect(screen_name,self.color,self.rect)
        text_render = font.render(self.text,True,'Black')
        text_rect = text_render.get_rect(center=self.rect.center)
        screen_name.blit(text_render,text_rect)
    def action_management(self,event):
        if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
            if self.rect.collidepoint(event.pos):
                return self.action()



