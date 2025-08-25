from interface import Display_text

Digit1 = None
Digit2 = None

def calculator_manager(button_pressed,screen):
    global Digit2 #Variable Digit2 initialized
    Digit1 = button_pressed
    try:
        Final = Digit2 + Digit1
        Digit2 = Final
    except TypeError:
        Final = Digit1
        Digit2 = Digit1

    #number = Display_text(300,200,str(Final),'Red')
    #number.draw_text(screen)

    return Final

