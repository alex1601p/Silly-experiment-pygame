import pygame
import sys

pygame.init()

font = pygame.font.Font(None,48)


class Button:
    def __init__(self,x,y,width,height,color,text):
        self.rect = pygame.Rect(x,y,width,height)
        self.color = color
        self.text = text
        
    def draw(self,screen_name):
        pygame.draw.rect(screen_name,self.color,self.rect)
        text_render = font.render(self.text,True,'Black')
        text_rect = text_render.get_rect(center=self.rect.center)
        screen_name.blit(text_render,text_rect)
    def action_management(self,event):
        return event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos)
    #    if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
    #        if self.rect.collidepoint(event.pos):
    #            return self.action()


class Display_text:
    def __init__(self,x,y,text,color):
        self.coordx = x
        self.coordy = y
        self.text = text
        self.color = color
    def draw_text(self,screen_name):
        text_surface = font.render(self.text,True,self.color)
        screen_name.blit(text_surface,(self.coordx,self.coordy))
