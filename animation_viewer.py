from pico2d import *

mag = 500

open_canvas()

move = load_image('move.png')  # 10 frames
jump = load_image('jump.png') # 5 frames
ladder = load_image('ladder.png') # 4 frames
attack = load_image('attack.png') # 3 frames


def move_character():
    size = [35, 40, 55, 45, 40, 35, 45, 50, 45, 35]

    start = 0
    for frame in size:
        clear_canvas()
        move.clip_draw(start, 0, frame, 100, 400, 300, mag, mag)
        update_canvas()
        start += frame
        delay(0.1)


def jump_character():
    size = [35, 35, 35, 40, 45]

    start = 0
    for frame in size:
        clear_canvas()
        jump.clip_draw(start, 0, frame, 100, 400, 300, mag, mag)
        update_canvas()
        start += frame
        delay(0.1)


def ladder_character():
    for frame in range(0, 4):
        clear_canvas()
        ladder.clip_draw(frame * 35, 0, 35, 100, 400, 300, mag, mag)
        update_canvas()
        delay(0.1)


def attack_character():
    size = [47, 48, 50]

    start = 0
    for frame in size:
        clear_canvas()
        attack.clip_draw(start, 0, frame, 100, 400, 300, mag, mag)
        update_canvas()
        start += frame
        delay(0.1)


while True:
    # for i in range(5):
    #     move_character()
    # delay(1)
    # for i in range(5):
    #     jump_character()
    # delay(1)
    # for i in range(5):
    #     ladder_character()
    # delay(1)
    for i in range(5):
        attack_character()
    delay(1)
close_canvas()
