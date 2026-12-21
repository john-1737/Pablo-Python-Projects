import pygame as pg
from pygame.locals import *
from PIL import Image
import random
import time

pg.init()
pg.font.init()
font = pg.font.SysFont(None, 48)
smallfont = pg.font.SysFont(None, 24)

def render_text(text, pos, center=False, color=(0, 0, 0), font=font):
    text_surface = font.render(text, True, color)
    rect = text_surface.get_rect()
    if center:
        width = rect.width/2
        height = rect.height/2
        screen.blit(text_surface, (pos[0]-width,  pos[1]-height))
    else:
        screen.blit(text_surface, pos)

def split_gif_into_frames(gif_path, right=False):
    """
    Splits an animated GIF into individual image frames.

    Args:
        gif_path (str): The path to the input GIF file.
        output_folder (str): The folder where individual frames will be saved.
    """
    frames = []
    with Image.open(gif_path) as im:
        for i in range(im.n_frames):
            im.seek(i)
            image_data = im.tobytes()
            image_size = im.size  # (width, height)
            image_mode = im.mode  # e.g., "RGB", "RGBA", "L"
            surface = pg.transform.flip(pg.transform.scale(pg.image.frombytes(image_data, image_size, image_mode).convert_alpha(), (250, 250)), right, False)
            frames.append(surface)
    frames.pop(0)
    return frames

screen = pg.display.set_mode((300, 300))
pg.display.set_caption('Dragon Realm')
caves = pg.image.load('caves.png').convert_alpha()
cave = pg.image.load('cave.png').convert_alpha()
dragon = split_gif_into_frames('dragon.gif')
while True:
    selected_cave = None
    while not selected_cave:
        for event in pg.event.get():
            if event.type == QUIT:
                pg.quit()
                exit()
            elif event.type == MOUSEBUTTONDOWN and event.button == 1:
                x, y = event.pos
                if y // 100 == 2:
                    x = x // 100
                    if x == 0:
                        selected_cave = 1
                    elif x == 2:
                        selected_cave = 2
        screen.fill((0, 0, 0))
        screen.blit(caves, (0, 0))
        render_text('You are in a land full of dragons. In', (0, 0), font=smallfont)
        render_text('front of you, you see two caves. In one', (0, 25), font=smallfont)
        render_text('cave, the dragon is friendly and will', (0, 50), font=smallfont)
        render_text('share his treasure with you. The other', (0, 75), font=smallfont)
        render_text('dragon is greedy and hungry, and will', (0, 100), font=smallfont)
        render_text('eat you on sight.', (0, 125), font=smallfont)
        render_text('Which cave will you go into? (1 or 2)', (0, 150), font=smallfont)
        render_text('Click a cave to enter it.', (0, 175), font=smallfont)
        render_text('1', (50, 275), center=True, color=(255, 255, 255))
        render_text('2', (250, 275), center=True, color=(255, 255, 255))
        pg.display.update()

    clock = pg.time.Clock()
    timer = 0
    text = ['You approach the cave...', 'It is dark and spooky...', 'A large dragon jumps out in front of', 'He opens his jaws and...', ('Gives you his treasure!' if random.choice((1, 2)) == 1 else 'Gobbles you down in one bite!')]
    text2 = ['','', 'you!', '', 'Do you want to play again?']
    playing = True
    while playing:
        for event in pg.event.get():
            if event.type == QUIT:
                pg.quit()
                exit()
            elif event.type == MOUSEBUTTONDOWN and event.button == 1 and timer > 240 + 34:
                x, y = event.pos
                if y // 50 == 1:
                    x = x // 100
                    if x == 0:
                        playing = False
                    elif x == 2:
                        pg.quit()
                        exit()
        screen.fill((16, 16, 16))
        if timer >= 240 and timer <= 240+34:
            screen.blit(dragon[timer-240], (50, 100))
        elif timer > 240 + 34:
            screen.blit(dragon[33], (50, 100))
        screen.blit(cave, (0, 0))
        if timer//120 >= len(text)-1:
            render_text(text[len(text)-1], (0, 0), font=smallfont)
            render_text(text2[len(text)-1], (0, 25), font=smallfont)
            pg.draw.rect(screen, (0, 255, 0), pg.Rect(0, 50, 100, 50))
            pg.draw.rect(screen, (255, 0, 0), pg.Rect(200, 50, 100, 50))
            render_text('Yes', (50, 75), center=True)
            render_text('No', (250, 75), center=True)
        else:
            render_text(text[timer//120], (0, 0), font=smallfont)
            render_text(text2[timer//120], (0, 25), font=smallfont)
        pg.display.update()
        clock.tick(60)
        timer += 1