from tkinter import Tk, StringVar, Canvas, Toplevel, BooleanVar
from tkinter.ttk import Frame, Label, Button, Separator
from geometrylab import main


def show_chapter(chapter):
    for i, j in enumerate(chapters):
        if i == chapter:
            j.grid()
        else:
            j.grid_remove()

def preview(title, exec_text):
    win = Toplevel(root)
    win.title(f'{title} Preview')
    snap_var = BooleanVar()
    external_var = BooleanVar()
    c = Canvas(win, width=300, height=300)
    c.grid(column=0, row=0, sticky='nwes')
    exec(exec_text)

def lab(i, k, l):
    win = Toplevel(root)
    main(f'Exercise {i+1}.{k+1}', l, win)

root = Tk()
chapter = 0

exercises = ''
with open('examples.txt') as f:
    exercises = f.read()

chapters = []
f = Frame(root)
f.grid(sticky='nwes')
root.title('Geometry Constructions')
contents = Frame(f)
contents.grid(column=0, row=0)
chapters.append(contents)
for i, j in enumerate(exercises.split('\n\n\n')):
    Button(contents, text=j.splitlines()[0], command=lambda i=i: show_chapter(i+1)).grid(column=0, row=i)
    f1 = Frame(f)
    Button(f1, text='< Back', command=lambda: show_chapter(0)).grid(column=0, row=0)
    Label(f1, text=j.splitlines()[0]).grid(column=1, row=0, columnspan=2)
    Separator(f1, orient='horizontal').grid(column=0, row=1, columnspan=3, sticky='ew')
    for k, l in enumerate('\n'.join(j.splitlines()[1:]).split('\n\n')):
        Label(f1, text=f'Exercise {i+1}.{k+1}').grid(column=0, row=k+2)
        Button(f1, text='Preview', command=lambda i=i, k=k, l=l: preview(f'Exercise {i+1}.{k+1}', l)).grid(column=1, row=k+2)
        Button(f1, text='Open in Geometry Lab', command=lambda i=i, k=k, l=l: lab(i, k, l)).grid(column=2, row=k+2)
    f1.grid(column=0, row=0)
    f1.grid_remove()
    chapters.append(f1)
root.mainloop()