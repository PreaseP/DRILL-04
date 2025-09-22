from pico2d import *

open_canvas()

move = load_image('move.png')  # 10 frames
jump = load_image('jump.png') # 5 frames
ladder = load_image('ladder.png') # 4 frames
attack = load_image('attack.png') # 3 frames


def move_character():
    pass


while True:
    move_character()
    move.clip_draw(0, 0, 35, 100, 400, 300, 400, 400)
    update_canvas()

close_canvas()
