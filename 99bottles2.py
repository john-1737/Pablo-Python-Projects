"""niNety-nniinE BoOttels of Mlik On teh waLl
By Al Sweigart al@inventwithpython.com
Print the full lyrics to one of the longest songs ever! The song
gets sillier and sillier with each verse. Press Ctrl-C to stop.
This code is available at https://nostarch.com/big-book-small-python-programming
Tags: short, scrolling, word"""

import random, sys, time
from tkinter import Tk, Text, IntVar, StringVar
from tkinter.ttk import Frame, Scale, Label, Button, Scrollbar
import os

# Set up the constants:
# (!) Try changing both of these to 0 to print all the lyrics at once.
SPEED = 0.01  # The pause in between printing letters.
LINE_PAUSE = 1.5  # The pause at the end of each line.

def wait(time):
    i = IntVar()
    root.timer_id = root.after(int(time*1000), lambda: i.set(1))
    root.wait_variable(i)

def add_text(text):
    t['state'] = 'normal'
    t.insert('end', text)
    t['state'] = 'disabled'

def slowPrint(text, pauseAmount=0.1):
    """Slowly print out the characters in text one at a time."""
    for character in text:
        # Set flush=True here so the text is immediately printed:
        add_text(character)  # end='' means no newline.
        if not song_started:
            return
        wait(pauseAmount)  # Pause in between each character.
    add_text('\n')  # Print a newline.
    t.see('end-1c')

bottles = 99  # This is the starting number of bottles.

# This list holds the string used for the lyrics:
lines = [' bottles of milk on the wall,',
         ' bottles of milk,',
         'Take one down, pass it around,',
         ' bottles of milk on the wall!']


def start_song():
    global song_started, song_stopped
    if song_started == True:
        song_started = False
        while song_stopped == False:
            root.update()
    song_started = True
    t['state'] = 'normal'
    t.delete('0.0', 'end')
    t['state'] = 'disabled'
    bottles = 99  # This is the starting number of bottles.
    # This list holds the string used for the lyrics:
    lines = [' bottles of milk on the wall,',
            ' bottles of milk,',
            'Take one down, pass it around,',
            ' bottles of milk on the wall!']
    while bottles > 0:  # Keep looping and display the lyrics.
        slowPrint(str(bottles) + lines[0], round(speed.get()/1000, 3))
        if not song_started:
            song_stopped = True
            return
        wait(round(speed.get()/100, 2))
        slowPrint(str(bottles) + lines[1], round(speed.get()/1000, 3))
        if not song_started:
            song_stopped = True
            return
        wait(round(speed.get()/100, 2))
        slowPrint(lines[2], round(speed.get()/1000, 3))
        if not song_started:
            song_stopped = True
            return
        wait(round(speed.get()/100, 2))
        bottles = bottles - 1  # Decrease the number of bottles by one.

        if bottles > 0:  # Print the last line of the current stanza.
            slowPrint(str(bottles) + lines[3], round(speed.get()/1000, 3))
        else:  # Print the last line of the entire song.
            slowPrint('No more'+ lines[3], round(speed.get()/1000, 3))
        if not song_started:
            song_stopped = True
            return

        wait(round(speed.get()/100, 2))
        add_text('\n')  # Print a newline.

        # Choose a random line to make "sillier":
        lineNum = random.randint(0, 3)

        # Make a list from the line string so we can edit it. (Strings
        # in Python are immutable.)
        line = list(lines[lineNum])

        effect = random.randint(0, 3)
        if effect == 0:  # Replace a character with a space.
            charIndex = random.randint(0, len(line) - 1)
            line[charIndex] = ' '
        elif effect == 1:  # Change the casing of a character.
            charIndex = random.randint(0, len(line) - 1)
            if line[charIndex].isupper():
                line[charIndex] = line[charIndex].lower()
            elif line[charIndex].islower():
                line[charIndex] = line[charIndex].upper()
        elif effect == 2:  # Transpose two characters.
            charIndex = random.randint(0, len(line) - 2)
            firstChar = line[charIndex]
            secondChar = line[charIndex + 1]
            line[charIndex] = secondChar
            line[charIndex + 1] = firstChar
        elif effect == 3:  # Double a character.
            charIndex = random.randint(0, len(line) - 2)
            line.insert(charIndex, line[charIndex])

        # Convert the line list back to a string and put it in lines:
        lines[lineNum] = ''.join(line)
    song_started = False

def set_speed(*args):
    speed_var.set(f'Speed: {speed.get()}')

def close_safe():
    root.protocol("WM_DELETE_WINDOW", "")
    if hasattr(root, 'timer_id') and root.timer_id:
        try:
            root.after_cancel(root.timer_id)
        except Exception:
            pass
    
    # Now it is completely safe to destroy the window instantly
    try:
        root.destroy()
    except Exception:
        pass

    # 3. FORCE KILL: Stop the entire program script immediately
    # This bypasses all python exceptions and halts the OS process thread instantly
    os._exit(0)

def reset():
    if song_started:
        root.after(0, start_song)
        root.after(10, start_song)
    else:
        root.after(0, start_song)

song_started = False
song_stopped = False
root = Tk()
root.title('niNety-nniinE BoOttels of Mlik On teh waLl')
f = Frame(root)
f.grid(sticky='nwes')
t = Text(f, width=40, font='TkTextFont', highlightthickness=0, state='disabled')
t.grid(column=0, row=0, columnspan=2, sticky='nwes')
s = Scrollbar(f, orient='vertical', command=t.yview)
t['yscrollcommand'] = s.set
s.grid(column=2, row=0, sticky='ns')
Button(f, text='Restart', command=reset).grid(column=0, row=1, rowspan=2)
speed_var = StringVar(value='Speed: 1')
Label(f, textvariable=speed_var).grid(column=1, row=1, columnspan=2)
speed = IntVar(value=1)
Scale(f, from_=1, to=10, variable=speed, command=set_speed).grid(column=1, row=2, columnspan=2)
root.protocol('WM_DELETE_WINDOW', close_safe)
root.update()
root.after(0, start_song)
root.mainloop()
