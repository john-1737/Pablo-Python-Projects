"""Million Dice Roll Statistics Simulator
By Al Sweigart al@inventwithpython.com
A simulation of one million dice rolls.
This code is available at https://nostarch.com/big-book-small-python-programming
Tags: tiny, beginner, math, simulation"""

import random, time
from PIL import Image, ImageTk
from tkinter import Tk, StringVar, messagebox
from tkinter.ttk import Treeview, Label, Entry, Button, Progressbar, Frame, Scrollbar
from os import _exit
rolling = False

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
            im.convert('RGBA')
            frames.append(ImageTk.PhotoImage(im))
    frames.pop(0)
    return frames

def stop_rolling():
    global rolling
    rolling = False
    l.grid_remove()
    b.grid_remove()
    r.config(text='Roll', default='active', command=roll_dice)

def roll_dice():
    global rolling
    rolling = True
    num = numvar.get()
    if not num.isdecimal():
        messagebox.showwarning('Please enter an integer.')
        return
    num = int(num)
    results = {}
    for i in range(num, (num * 6) + 1):
        results[i] = 0
    l.grid()
    b.grid()
    r.config(text='Stop Rolling', default='normal', command=stop_rolling)

    # Simulate dice rolls:
    frame = 0
    root.update()
    for i in range(1000000):
        if i % 1000 == 0:
            l.config(text=f'Simulating 1,000,000 rolls of {num} dice...\n{int(round(i / 10000, 0))}% done...')
            b.config(value=i/10000)
            root.update()

        total = 0
        for j in range(num):
            total = total + random.randint(1, 6)
        results[total] = results[total] + 1
        frame += 1
        frame %= len(frames)*5000
        if not rolling:
            return
    l.grid_remove()
    b.grid_remove()
    r.config(text='Roll', default='active', command=roll_dice)
    rolling = False

    # Display results:
    for i in t.get_children():
        t.delete(i)
    for i in range(num, (num * 6) + 1):
        roll = results[i]
        percentage = round(results[i] / 10000, 1)
        t.insert('', 'end', text=i, values=(roll, percentage))

root = Tk()
root.title('Million Dice Roll Statistics Simulator')
numvar = StringVar()
sidesvar = StringVar()
f = Frame(root)
f.grid(sticky='nwes')
Label(f, text='Enter the number of sides (default is 6):').grid(column=0, row=0)
Entry(f, textvariable=sidesvar).grid(column=0, row=1)
Label(f, text='Enter how many dice you want to roll:').grid(column=1, row=0)
Entry(f, textvariable=numvar).grid(column=1, row=1)
r = Button(f, text='Roll', default='active', command=roll_dice)
r.grid(column=0, row=2, columnspan=3)
l = Label(f)
l.grid(column=0, row=3, columnspan=3); l.grid_remove()
b = Progressbar(f)
b.grid(column=0, row=4, columnspan=3); b.grid_remove()
t = Treeview(f, columns=('rolls', 'percentage'))
t.heading('#0', text='Total')
t.heading('rolls', text='Rolls')
t.heading('percentage', text='Percentage')
t.grid(column=0, row=5, columnspan=2, sticky='nwes')
s = Scrollbar(f, orient='vertical', command=t.yview)
t['yscrollcommand'] = s.set
s.grid(column=2, row=5, sticky='ns')
frames = split_gif_into_frames('die_animated.gif')
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
f.columnconfigure(1, weight=2)
f.columnconfigure(0, weight=2)
f.rowconfigure(5, weight=1)
root.protocol('WM_DELETE_WINDOW', lambda: _exit(0))
root.mainloop()