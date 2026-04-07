"""
File: StepUp.py
Name:zack
------------------------
This program demonstrates how Karel picks up a beeper
at Street 1 Avenue 2 and moves it to Street 2 Avenue 4.

By guiding Karel step by step, we will practice writing
clear and well-structured commands. At the end of the
program, Karel will be facing East at Street 2 Avenue 5.
"""

from karel.stanfordkarel import *

def move_left():
    turn_left()
    move()
def move_right():
    for i in range(3):
        turn_left()
    move()
def put_99():
    for i in range(99):
        put_beeper()
def main():
    move()
    pick_beeper()
    move()
    move_left()
    move_right()
    put_99()
    move()



# ----- DO NOT MODIFY CODE BELOW THIS LINE ----- #
if __name__ == '__main__':
    execute_karel_task(main)
