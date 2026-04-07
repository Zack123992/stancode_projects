"""
File: PotholeFilling.py
Name:zack
--------------------------
This program demonstrates how Karel fills multiple potholes
by using decomposition.

In this program, we will guide Karel to fix three potholes
on the road. Instead of writing all the commands in one place,
we will practice breaking a big task into smaller, reusable
functions to make the program clearer and easier to manage.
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
    for i in range(3):
        move()
        move_right()
        put_99()
        turn_left()
        move_left()
        move_right()

# ----- DO NOT EDIT CODE BELOW THIS LINE ----- #
if __name__ == '__main__':
    execute_karel_task(main)
