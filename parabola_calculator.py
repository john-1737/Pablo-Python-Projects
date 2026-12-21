from tkinter import Tk, Canvas, IntVar, Toplevel, Text, Menu, PhotoImage, BooleanVar, StringVar
from tkinter.ttk import Label, Frame, Spinbox, Scrollbar, Menubutton, Style
from tkinter.font import Font, nametofont
from PIL import Image, ImageTk

def show_how():
    win = Toplevel(root)
    win.title('How does the Parabola Calculator work?')
    f = Frame(win)
    f.grid(sticky='nwes')
    c = Canvas(f, width=404, height=300)
    c.grid(sticky='nwes')
    c.create_image(2, 4, image=image, anchor='nw')
    s = Scrollbar(f, orient='vertical', command=c.yview)
    c.configure(scrollregion=c.bbox('all'), yscrollcommand=s.set)
    s.grid(column=1, row=0, sticky='ns')
    win.columnconfigure(0, weight=1)
    win.rowconfigure(0, weight=1)
    win.resizable(False, True)
    f.columnconfigure(0, weight=1)
    f.rowconfigure(0, weight=1)
    win.geometry('425x300')

    m = Menu(win)
    win['menu'] = m
    winmenu = Menu(m, name='window')
    m.add_cascade(menu=winmenu, label='Window')
    winmenu.add_command(label='Reset Size', command=lambda: win.geometry('425x300'))

def add_heading(text):
    t.insert('end', text, ('title2'))
    contents.append((text.strip(), t.index('end')))

def show_help():
    global t, contents
    win = Toplevel(root)
    win.title('Parabola Calculator Help')
    win.geometry('740x415')
    f = Frame(win)
    f.grid(sticky='nwes')
    contents = []
    title = nametofont('TkTextFont').actual()
    title['weight'] = 'bold'
    title['size'] = 30
    title2 = nametofont('TkTextFont').actual()
    title2['weight'] = 'bold'
    title2['size'] = 20
    t = Text(f, highlightthickness=0, font='TkTextFont', wrap='word')
    t.grid(column=0, row=1, sticky='nwes')
    t.tag_configure('title', font=Font(**title))
    t.tag_configure('title2', font=Font(**title2))
    t.insert('end', 'Parabola Calculator Help', ('title'))
    add_heading('\n\nAbout Parabola Calculator')
    t.insert('end', '\n\nParabola Calculator is an app that calculates products with a line in between two points on a parabola.')
    add_heading('\n\nUsing Parabola Calculator')
    t.insert('end', '\n\nTo use Parabola Calculator, simply select the numbers you wish to multiply with the arrow buttons. The answer will be shown on the parabola.\n')
    t.insert('end', 'The answer will appear as a white circle, if you have the magnifier on.\n')
    add_heading('\n\nParabola Calculator Configurations')
    t.insert('end', '\n\nThere are 3 configurations in the Settings menu, located within the app menu, and they are as follows:\n')
    t.insert('end', 'Show Magnifier: Shows and hides the magnifier, or the big circle located above the product. This setting is on by default.\n')
    t.insert('end', 'Highlight Selected Numbers: Highlights the two numbers to be multiplied. This setting is off by default.\n')
    t.insert('end', 'Show Solution: Shows the product under the two selecters. This setting is off by default.\n')
    add_heading('\n\nThemes')
    t.insert('end', '\n\nYou can change how the UI and canvas look in the Themes menu, located within the app menu.')
    t.insert('end', '\n\nInside the Themes menu, there are two menus, UI Themes and Canvas Themes.')
    t.insert('end', '\nUI Themes allow you to modify how the UI looks by selecting a set of themes, chosen by your operating system.')
    t.insert('end', '\nCanvas Themes allow you to modify how the parabola canvas looks by selecting the following themes:\n')
    t.insert('end', 'Light: The default white theme.\n')
    t.insert('end', 'Dark: A black theme.\n')
    t.insert('end', 'System: A theme to blend in with the rest of the UI.')
    t.insert('end', '\n\nThe first theme in the themes menus is usually the default theme.')
    t['state'] = 'disabled'
    s = Scrollbar(f, orient='vertical', command=t.yview)
    t['yscrollcommand'] = s.set
    s.grid(column=1, row=1, sticky='ns')
    toc = Menu(win)
    Menubutton(f, text='Table of Contents', menu=toc).grid(column=0, row=0, columnspan=2)
    for i in contents:
        toc.add_command(label=i[0], command=lambda j=i[1]:t.see(j))
    win.columnconfigure(0, weight=1)
    win.rowconfigure(0, weight=1)
    f.columnconfigure(0, weight=1)
    f.rowconfigure(1, weight=1)

    m = Menu(win)
    win['menu'] = m
    winmenu = Menu(m, name='window')
    m.add_cascade(menu=winmenu, label='Window')
    winmenu.add_command(label='Reset Size', command=lambda: win.geometry('740x415'))

def update(*args):
    c.delete('line')
    c.create_line(((-digit1.get())*10+HIGHEST*10+10), ((digit1.get()**2)*10+10), digit2.get()*10+HIGHEST*10+10, (digit2.get()**2)*10+10, tags='line', fill='red')
    for i in (-digit1.get(), digit2.get()):
        c.create_oval((i*10+HIGHEST*10+5, (i**2)*10+5, i*10+HIGHEST*10+15, (i**2)*10+15), fill='yellow' if highlight_digits.get() else 'green', width=0, tags='line')
        c.create_text(i*10+HIGHEST*10+10, (i**2)*10+10, text=abs(i), font=('Helvetica', 10), tags='line')
    product = digit1.get() * digit2.get()
    if show_magnifier.get():
        c.create_oval(HIGHEST*10+2, product*10+2, HIGHEST*10+18, product*10+18, fill='white', outline='black', tags='line')
        c.create_text(HIGHEST*10+10, product*10+10, text=product, font=('Helvetica', 12), tags='line')
    solution.set(f'Solution: {product}')

def update_solution():
    if show_solution.get():
        solutionl.grid()
    else:
        solutionl.grid_remove()

def set_canvas_style(color):
    c.config(background=color)
    c.itemconfig('outlined', outline='white' if color == 'black' else 'black')
    c.itemconfig('white/black', fill='white' if color == 'black' else 'black')
    c.itemconfig('gray', fill='gray20' if color == 'black' else 'gray80')
    update()

root = Tk()
root.title('Parabola Calculator')
f = Frame(root)
f.grid(sticky='nwes')
HIGHEST = 7
c = Canvas(f, width=HIGHEST*20+20, height=(HIGHEST**2)*10+20)
c.grid(column=0, row=0, sticky='nwes', columnspan=2)
squares = []
for i in range(-HIGHEST*10, HIGHEST*10+1):
    squares.append((i+HIGHEST*10+10, (i**2)/10+10))
squares += squares[::-1]
for i in range(HIGHEST*2+2):
    c.create_line(i*10, 0, i*10, (HIGHEST**2)*10+20, fill='gray80', tags='gray')
for i in range(HIGHEST**2+2):
    c.create_line(0, i*10, HIGHEST*20+20, i*10, fill='gray80', tags='gray')
c.create_polygon(*squares, fill='white', outline='black', tags='outlined')
for i in range(-HIGHEST, HIGHEST+1):
    c.create_oval((i*10+HIGHEST*10+5, (i**2)*10+5, i*10+HIGHEST*10+15, (i**2)*10+15), fill='green', width=0)
    c.create_text(i*10+HIGHEST*10+10, (i**2)*10+10, text=abs(i), font=('Helvetica', 10))
for i in range(HIGHEST**2+1):
    c.create_text(HIGHEST*10+10, i*10+10, text=i, font=('Helvetica', 10), tags='white/black')

im = Image.open('howparabolacalculator.png')
im = im.resize((400, 544))
image = ImageTk.PhotoImage(im)

Label(f, text='Digit 1:').grid(column=0, row=1)
Label(f, text='Digit 2:').grid(column=1, row=1)
digit1 = IntVar()
digit2 = IntVar()
digit1.trace_add('write', update)
digit2.trace_add('write', update)
solution = StringVar(value='Solution: 0')
Spinbox(f, state='readonly', from_=0, to=HIGHEST, textvariable=digit1, width=2, wrap=True).grid(column=0, row=2)
Spinbox(f, state='readonly', from_=0, to=HIGHEST, textvariable=digit2, width=2, wrap=True).grid(column=1, row=2)
solutionl = Label(f, textvariable=solution)
solutionl.grid(column=0, row=3, columnspan=2) ; solutionl.grid_remove()

c.create_line((-(digit1.get())*10+HIGHEST*10+10), (digit1.get()**2)*10+10, digit2.get()*10+HIGHEST*10+10, (digit2.get()**2)*10+10, tags='line', fill='red')
for i in (-digit1.get(), digit2.get()):
    c.create_oval((i*10+HIGHEST*10+5, (i**2)*10+5, i*10+HIGHEST*10+15, (i**2)*10+15), fill='green', width=0, tags='line')
    c.create_text(i*10+HIGHEST*10+10, (i**2)*10+10, text=abs(i), font=('Helvetica', 10), tags='line')
product = digit1.get() * digit2.get()
c.create_oval(HIGHEST*10+2, product*10+2, HIGHEST*10+18, product*10+18, fill='white', outline='black', tags='line')
c.create_text(HIGHEST*10+10, product*10+10, text=product, font=('Helvetica', 12), tags='line')
root.resizable(False, False)

m = Menu(root)
appmenu = Menu(m, name='apple')
m.add_cascade(menu=appmenu)
settings = Menu(appmenu)
appmenu.add_cascade(menu=settings, label='Parabola Calculator Settings')
show_magnifier = BooleanVar(value=True)
highlight_digits = BooleanVar()
show_solution = BooleanVar()
settings.add_checkbutton(variable=show_magnifier, onvalue=True, offvalue=False, label='Show Magnifier', command=update)
settings.add_checkbutton(variable=highlight_digits, onvalue=True, offvalue=False, label='Highlight Selected Numbers', command=update)
settings.add_checkbutton(variable=show_solution, onvalue=True, offvalue=False, label='Show Solution', command=update_solution)
style = Style()
theme = StringVar(value='aqua')
ctheme = StringVar(value='white')
theme_menu = Menu(appmenu)
ui_theme_menu = Menu(theme_menu)
for i in style.theme_names():
    ui_theme_menu.add_radiobutton(label=i.title(), command=lambda i=i: style.theme_use(i), value=i, variable=theme)
theme_menu.add_cascade(menu=ui_theme_menu, label='UI Themes')
c_theme_menu = Menu(theme_menu)
c_theme_menu.add_radiobutton(label='Light', command=lambda: set_canvas_style('white'), value='white', variable=ctheme)
c_theme_menu.add_radiobutton(label='Dark', command=lambda: set_canvas_style('black'), value='black', variable=ctheme)
c_theme_menu.add_radiobutton(label='System', command=lambda: set_canvas_style('systemWindowHeaderBackground'), value='systemWindowHeaderBackground', variable=ctheme)
theme_menu.add_cascade(menu=c_theme_menu, label='Canvas Themes')
appmenu.add_cascade(menu=theme_menu, label='Themes')
help = Menu(m)
help.add_command(command=show_help, label='Parabola Calculator Help')
help.add_command(command=show_how, label='How does the Parabola Calculator work?')
m.add_cascade(menu=help, label='Help')
root['menu'] = m

root.mainloop()