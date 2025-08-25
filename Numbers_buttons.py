import pygame,sys

from interface import *

button_width = 50
button_height = 48
x1_colm = 415
x2_colm = 505
x3_colm = 598
x4_colm = 717
y1_row = 320
y2_row = 385
y3_row = 453
y4_row = 520

def print_number():
    number = number_1.text
    print(number)

number_1 = Button(x1_colm,y1_row,button_width,button_height,'red','1')
number_2 = Button(x2_colm,y1_row,button_width,button_height,'red','2')
number_3 = Button(x3_colm,y1_row,button_width,button_height,'red','3')
number_4 = Button(x1_colm,y2_row,button_width,button_height,'red','4')
number_5 = Button(x2_colm,y2_row,button_width,button_height,'red','5')
number_6 = Button(x3_colm,y2_row,button_width,button_height,'red','6')
number_7 = Button(x1_colm,y3_row,button_width,button_height,'red','7')
number_8 = Button(x2_colm,y3_row,button_width,button_height,'red','8')
number_9 = Button(x3_colm,y3_row,button_width,button_height,'red','9')
number_0 = Button(x1_colm,y4_row,button_width,button_height,'red','0')
point = Button(x2_colm,y4_row,button_width,button_height,'red','.')
equal = Button(x3_colm,y4_row,button_width,button_height,'blue','=')
plus = Button(x4_colm,y1_row,button_width,button_height,'orange','+')


#Detects the activation of each button of the calculator
def event_activation(event):
    if(number_1.action_management(event)):
        button_pressed = '1'
    if(number_2.action_management(event)):
        button_pressed = '2'
    if(number_3.action_management(event)):
        button_pressed = '3'
    if(number_4.action_management(event)):
        button_pressed = '4'
    if(number_5.action_management(event)):
        button_pressed = '5'
    if(number_6.action_management(event)):
        button_pressed = '6'
    if(number_7.action_management(event)):
        button_pressed = '7'
    if(number_8.action_management(event)):
        button_pressed = '8'
    if(number_9.action_management(event)):
        button_pressed = '9'
    if(number_0.action_management(event)):
        button_pressed = '0'
    point.action_management(event)
    equal.action_management(event)
    plus.action_management(event)
    return button_pressed

def buttons_draw(screen):
    number_1.draw(screen)
    number_2.draw(screen)
    number_3.draw(screen)
    number_4.draw(screen)
    number_5.draw(screen)
    number_6.draw(screen)
    number_7.draw(screen)
    number_8.draw(screen)
    number_9.draw(screen)
    number_0.draw(screen)
    point.draw(screen)
    equal.draw(screen)
    plus.draw(screen)


