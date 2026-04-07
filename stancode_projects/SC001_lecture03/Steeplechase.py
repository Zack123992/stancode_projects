"""
File: Steeplechase.py
Name: TODO:
---------------------------------
TODO:
"""

from karel.stanfordkarel import *


def main():
    """
    Karel crosses hurdles in a 12x12 world
    with a for loop 
    """
    for i in range(18):
        if front_is_clear():
            move()
            down()
        else:
            jump()



def jump():
    """
    pre:east
    post:east
    """
    while not front_is_clear():
        turn_left()
        move()
        turn_right()

def turn_right():
    for i in range(3):
        turn_left()
def down():
    while right_is_clear():
        turn_right()
        move()
        turn_left()
    else:
        pass



# ----- DO NOT MODIFY CODE BELOW THIS LINE ----- #
if __name__ == '__main__':
    execute_karel_task(main)
