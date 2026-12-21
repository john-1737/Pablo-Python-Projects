from tkinter import Tk, Canvas, PhotoImage, Menu, filedialog, messagebox, BooleanVar, StringVar, TclError
from tkinter.ttk import Frame, Label, Button, Scrollbar, Menubutton, Style
from geometryhelp import geometry_text
from math import sqrt

get_circle = lambda x_start, y_start, x_diff, y_diff: (x_start-get_radius(x_diff-x_start, y_diff-y_start), y_start-get_radius(x_diff-x_start, y_diff-y_start), x_start+get_radius(x_diff-x_start, y_diff-y_start), y_start+get_radius(x_diff-x_start, y_diff-y_start))
get_radius = lambda x_diff, y_diff: sqrt(x_diff**2+y_diff**2)

def open_file():
    global filename, compass_length, points
    filename = filedialog.askopenfilename(title='Select file to open', filetypes=[('Text Files', '*.txt')])
    if filename == '':
        return
    with open(filename) as f:
        filetext = f.read()
    result = messagebox.askyesnocancel(message='Unsaved Files', detail='The current file is unsaved. Do you want to save it?', icon='warning') if root.attributes('-modified') else False
    if result == True:
        save_file()
    if result != None:
        # if messagebox.askyesno(message='Are you sure you want to lose your current lab?', detail='To save it, select File>Save As.'):
        c.delete('all')
        compass_length = 0
        points = []
        external_var.set(False)
        snap_var.set(False)
        try:
            exec(filetext)
            root.title(f'{filename} in Geometry Lab')
        except Exception as e:
            messagebox.showwarning(message='There was an error in the file as it was executed.', detail=f'{type(e).__name__}: {str(e)}')
        save_alert(False)
        get_points()
    if c.cget('background') == 'black':
        c.itemconfig('circle', outline='white')
        c.itemconfig('line', fill='white')
    else:
        c.itemconfig('circle', outline='black')
        c.itemconfig('line', fill='black')
    c.configure(scrollregion=c.bbox("all"))

def read_text(text):
    global compass_length, points
    try:
        exec(text)
    except Exception as e:
        messagebox.showwarning(message='There was an error in the file as it was executed.', detail=f'{type(e).__name__}: {str(e)}')
    if c.cget('background') == 'black':
        c.itemconfig('circle', outline='white')
        c.itemconfig('line', fill='white')
    else:
        c.itemconfig('circle', outline='black')
        c.itemconfig('line', fill='black')
    get_points()
    c.config(scrollregion=c.bbox('all'))

def save_file():
    global filename
    if filename == 'Untitled':
        filename = filedialog.asksaveasfilename(title='Select file name to save as', filetypes=[('Text Files', '*.txt')])
    if filename == '':
        return
    filetext=f'''external_var.set({external_var.get()})
snap_var.set({snap_var.get()})'''
    for i in c.find_all():
        try:
            filetext += f'\nc.create_{c.type(i)}({str(tuple(c.coords(i)))}, width=1, fill=\'{c.itemcget(i, "fill")}\', tags={c.gettags(i)}, outline=\'{c.itemcget(i, "outline")}\')'
        except TclError:
            filetext += f'\nc.create_{c.type(i)}({str(tuple(c.coords(i)))}, width=1, fill=\'{c.itemcget(i, "fill")}\', tags={c.gettags(i)})'
    with open(filename, 'w') as f:
        f.write(filetext)
    root.title(f'{filename} in Geometry Lab')
    save_alert(False)

def save_file_as():
    global filename
    filename = filedialog.asksaveasfilename(title='Select file name to save as', filetypes=[('Text Files', '*.txt')])
    if filename == '':
        return
    filetext=f'''
external_var.set({external_var.get()})
snap_var.set({snap_var.get()})'''
    for i in c.find_all():
        try:
            filetext += f'\nc.create_{c.type(i)}({str(tuple(c.coords(i)))}, width=1, fill=\'{c.itemcget(i, "fill")}\', tags={c.gettags(i)}, outline=\'{c.itemcget(i, "outline")}\')'
        except TclError:
            filetext += f'\nc.create_{c.type(i)}({str(tuple(c.coords(i)))}, width=1, fill=\'{c.itemcget(i, "fill")}\', tags={c.gettags(i)})'
    with open(filename, 'w') as f:
        f.write(filetext)
    root.title(f'{filename} in Geometry Lab')
    save_alert(False)

def new_file():
    global filename
    filename = None
    result = messagebox.askyesnocancel(message='Unsaved Files', detail='The current file is unsaved. Do you want to save it?', icon='warning') if root.attributes('-modified') else False
    if result == True:
        save_file()
    if result != None:
        # if messagebox.askyesno(message='Are you sure you want to lose your current lab?', detail='To save it, select File>Save As.'):
        root.title(f'Untitled in Geometry Lab')
        c.delete('all')
        compass_length = 0
        points = []
        external_var.set(False)
        snap_var.set(False)
        save_alert(False)
    c.configure(scrollregion=(0, 0, 300, 300))

def start_line(event):
    global startx, starty
    startx, starty = nearest_point(c.canvasx(event.x), c.canvasy(event.y))

def add_line(event):
    c.delete('drawing line')
    x, y = c.canvasx(event.x), c.canvasy(event.y)
    nx, ny = nearest_point(x, y)
    if snap_var.get():
        measure_var.set(f'Line length: {round(get_radius(startx-x, starty-y), 1)}\nLine length after snap: {round(get_radius(startx-nx, starty-ny), 1)}')
    else:
        measure_var.set(f'Line length: {round(get_radius(startx-x, starty-y), 1)}')
    c.create_line((startx, starty, x, y), width=1, tags=['drawing line'], fill='blue')
    c.config(scrollregion=c.bbox('all'))

def end_line(event):
    c.delete('drawing line')
    measure_var.set(f'Compass guide length: {round(compass_length, 1)}' if external_var.get() else '')
    x, y = nearest_point(c.canvasx(event.x), c.canvasy(event.y))
    c.create_line((startx, starty, x, y), width=1, fill = 'white' if c.cget('background') == 'black' else 'black', tags='line')
    save_alert(True)
    c.config(scrollregion=c.bbox('all'))

def start_guide(event):
    if external_var.get():
        c.delete('guide')
        global startx, starty
        startx, starty = nearest_point(c.canvasx(event.x), c.canvasy(event.y))

def add_guide(event):
    if external_var.get():
        c.delete('drawing guide')
        x, y = c.canvasx(event.x), c.canvasy(event.y)
        nx, ny = nearest_point(x, y)
        if snap_var.get():
            measure_var.set(f'Compass guide length: {round(get_radius(startx-x, starty-y), 1)}\nCompass guide length after snap: {round(get_radius(startx-nx, starty-ny), 1)}')
        else:
            measure_var.set(f'Compass guide length: {round(get_radius(startx-x, starty-y), 1)}')
        c.create_line((startx, starty, x, y), width=1, tags=['drawing guide'], fill='magenta')
    c.config(scrollregion=c.bbox('all'))

def end_guide(event):
    if external_var.get():
        global compass_length
        c.delete('drawing guide')
        x, y = nearest_point(c.canvasx(event.x), c.canvasy(event.y))
        c.create_line((startx, starty, x, y), width=1, fill='red', tags='guide')
        compass_length = get_radius(startx-x, starty-y)
        measure_var.set(f'Compass guide length: {round(compass_length, 1)}')
        root.update_idletasks()
        save_alert(True)
    c.config(scrollregion=c.bbox('all'))
    
def add_circle(event):
    c.delete('drawing circle')
    x, y = c.canvasx(event.x), c.canvasy(event.y)
    nx, ny = nearest_point(x, y)
    if snap_var.get():
        measure_var.set(f'Circle radius: {round(get_radius(startx-x, starty-y), 1)}\nCircle radius after snap: {round(get_radius(startx-nx, starty-ny), 1)}')
    else:
        measure_var.set(f'Circle radius: {round(get_radius(startx-x, starty-y), 1)}')
    c.create_oval(get_circle(startx, starty, x, y), width=1, tags=['drawing circle'], outline='blue')
    c.config(scrollregion=c.bbox('all'))

def end_circle(event):
    c.delete('drawing circle')
    measure_var.set('')
    x, y = nearest_point(c.canvasx(event.x), c.canvasy(event.y))
    c.create_oval(get_circle(startx, starty, x, y), width=1, tags='circle', outline = 'white' if c.cget('background') == 'black' else 'black')
    save_alert(True)
    c.config(scrollregion=c.bbox('all'))

def draw_guided_circle(event):
    guide_points = c.coords(c.find_withtag('guide')[0])
    compass_length = get_radius(guide_points[0]-guide_points[2], guide_points[1]-guide_points[3])
    x, y = nearest_point(c.canvasx(event.x), c.canvasy(event.y))
    c.create_oval((x-compass_length, y-compass_length, x+compass_length, y+compass_length), tags='circle', outline = 'white' if c.cget('background') == 'black' else 'black')
    save_alert(True)
    c.config(scrollregion=c.bbox('all'))

def switch(new_mode):
    global mode
    mode = ('straightedge', 'compass', 'point', 'eraser')[new_mode]
    mode_buttons = (straightedge, compass, point, eraser)
    for i, j in enumerate(mode_buttons):
        if i == new_mode:
            j['default'] = 'active'
        else:
            j['default'] = 'normal'
    controls.configure(image=(straightedge_picture, compass_picture, point_picture, eraser_picture)[new_mode])

def delete_shape(event):
    if mode == 'eraser':
        tag = c.gettags('current')[0]
        if tag == 'guide':
            pass
        elif tag == 'point':
            c.delete('current')
            get_points()
        else:
            c.delete('current')
    save_alert(True)
    c.config(scrollregion=c.bbox('all'))

def _(*args, **kwargs):
    pass

def reset_external():
    global compass_length
    c.delete('drawing guide', 'guide')
    compass_length = 0
    measure_var.set(f'Compass guide length: {round(compass_length, 1)}' if external_var.get() else '')
    save_alert(True)

def get_points():
    global points
    points = []
    for i in c.find_all():
        if 'point' in c.gettags(i):
            points.append((c.coords(i)[0]+2, c.coords(i)[1]+2))

def nearest_point(x, y):
    if snap_var.get() == False:
        return x, y
    point_distances = []
    for i in points:
        point_distances.append((i[0], i[1], get_radius(x-i[0], y-i[1])))
    lowest_distance = 3000
    lowest_point = [0, 0]
    for i in point_distances:
        if i[2] < lowest_distance:
            lowest_distance = i[2]
            lowest_point = (i[0], i[1])
    return lowest_point
            
def add_point(event):
    x, y = c.canvasx(event.x), c.canvasy(event.y)
    c.create_oval(x-2, y-2, x+2, y+2, fill='green', outline='green', tags='point')
    get_points()
    c.config(scrollregion=c.bbox('all'))

def set_canvas_style(color):
    c.configure(background=color)
    if color == 'black':
        c.itemconfig('circle', outline='white')
        c.itemconfig('line', fill='white')
    else:
        c.itemconfig('circle', outline='black')
        c.itemconfig('line', fill='black')

def show_measure():
    if show_measure_var.get():
        if messagebox.askokcancel(message='Show Measurements', detail='If you are using this app for a school assignment, it is likely that your teacher will tell you that you cannot use a ruler to measure line segments.\nOnly use measurements if you are using this project for art or if your teacher said you could measure line segments.', icon='warning'):
            measure.grid()
        else:
            show_measure_var.set(False)
    else:
        measure.grid_remove()

def confirm_exit():
    result = messagebox.askyesnocancel(message='Unsaved Files', detail='The current file is unsaved. Do you want to save it?', icon='warning')
    if result == True:
        save_file()
        root.destroy()
    elif result == False:
        root.destroy()

def check_resize(event):
    if event.widget == root:
        if root.winfo_width() < 165:
            straightedge.grid_remove()
            compass.grid_remove()
            point.grid_remove()
            eraser.grid_remove()
            controls.grid()
        else:
            straightedge.grid()
            compass.grid()
            point.grid()
            eraser.grid()
            controls.grid_remove()

def save_alert(on):
    if on:
        root.attributes('-modified', 1)
        root.protocol('WM_DELETE_WINDOW', confirm_exit)
    else:
        root.attributes('-modified', 0)
        root.protocol('WM_DELETE_WINDOW', root.destroy)

def about():
    messagebox.showinfo(message='Geometry Lab', detail='''This is Geometry Lab.
    This program was created using Python's Tkinter library.''')

def main(title='Untitled', text='', r=None):
    global root, c, external_var, snap_var, measure_var, compass, point, straightedge, eraser, show_measure_var, measure, mode, points, compass_length, filename, controls, straightedge_picture, compass_picture, point_picture, eraser_picture
    filename = title
    if r == None:
        root = Tk()
    else:
        root = r
    root.title(f'{title} in Geometry Lab')
    root.bind('<Configure>', check_resize)
    f = Frame(root)
    f.grid(sticky='nwes')
    f2 = Frame(f)
    f2.grid(column=0, row=0, sticky='nwes', columnspan=4)
    mode = 'straightedge'
    compass_length = 0
    external_var = BooleanVar()
    snap_var = BooleanVar()
    measure_var = StringVar()
    show_measure_var = BooleanVar()
    points = []

    start_object = lambda event: ((draw_guided_circle if external_var.get() else start_line) if mode == 'compass' else (add_point if mode == 'point' else start_line))(event)
    add_shape = lambda event: {'straightedge': add_line, 'compass': _ if external_var.get() else add_circle}.get(mode, _)(event)
    end_shape = lambda event: {'straightedge': end_line, 'compass': _ if external_var.get() else end_circle}.get(mode, _)(event)

    c = Canvas(f2, width=300, height=300, background='white')
    c.grid(column=0, row=0, sticky='nwes')
    sb = Scrollbar(f2, orient='vertical', command=c.yview)
    c['yscrollcommand'] = sb.set
    sb.grid(column=1, row=0, sticky='ns')
    sb2 = Scrollbar(f2, orient='horizontal', command=c.xview)
    c['xscrollcommand'] = sb2.set
    sb2.grid(column=0, row=1, sticky='ew')

    c.bind("<Button-1>", start_object)
    c.bind("<B1-Motion>", add_shape)
    c.bind("<B1-ButtonRelease>", end_shape)
    c.bind("<Button-2>", start_guide)
    c.bind("<B2-Motion>", add_guide)
    c.bind("<B2-ButtonRelease>", end_guide)
    c.tag_bind('all', '<Button-1>', delete_shape)
    c.configure(scrollregion=c.bbox("all"))
    straightedge_picture = PhotoImage(file='straightedge.png')
    compass_picture = PhotoImage(file='compass.png')
    eraser_picture = PhotoImage(file='eraser.png')
    point_picture = PhotoImage(file='point.png')
    straightedge = Button(f, image=straightedge_picture, default='active', command=lambda: switch(0))
    straightedge.grid(column=0, row=1)
    compass = Button(f, image=compass_picture, command=lambda: switch(1))
    compass.grid(column=1, row=1)
    point = Button(f, image=point_picture, command=lambda: switch(2))
    point.grid(column=2, row=1)
    eraser = Button(f, image=eraser_picture, command=lambda: switch(3))
    eraser.grid(column=3, row=1)
    controls_var = StringVar(value='0')
    controls = Menubutton(root, image=straightedge_picture)
    controls_menu = Menu(controls)
    controls_menu.add_radiobutton(image=straightedge_picture, label='Straightedge', value='0', command=lambda: switch(0), variable=controls_var)
    controls_menu.add_radiobutton(image=compass_picture, label='Compass', value='1', command=lambda: switch(1), variable=controls_var)
    controls_menu.add_radiobutton(image=point_picture, label='Point', value='2', command=lambda: switch(2), variable=controls_var)
    controls_menu.add_radiobutton(image=eraser_picture, label='Eraser', value='3', command=lambda: switch(3), variable=controls_var)
    controls['menu'] = controls_menu
    controls.grid(column=0, row=1, columnspan=4) ; controls.grid_remove()

    measure = Label(f2, textvariable=measure_var)
    measure.grid(column=0, row=2, columnspan=2)
    measure.grid_remove()

    root.geometry('320x355')

    root.option_add('*tearoff', 'false')
    m = Menu(root)
    appmenu = Menu(m, name='apple')
    m.add_cascade(menu=appmenu)
    appmenu.add_command(label='About Geometry Lab', command=about)
    filemenu = Menu(m)
    m.add_cascade(menu=filemenu, label='File')
    filemenu.add_command(label='New', command=new_file, accelerator='Command-N')
    root.bind_all('<Command-n>', lambda e: new_file())
    filemenu.add_command(label='Open', command=open_file, accelerator='Command-O')
    root.bind_all('<Command-o>', lambda e: open_file())
    filemenu.add_command(label='Save', command=save_file, accelerator='Command-S')
    root.bind_all('<Command-s>', lambda e: save_file())
    filemenu.add_command(label='Save As', command=save_file, accelerator='Shift-Command-S')
    root.bind_all('<Command-Shift-S>', lambda e: save_file_as())
    drawmenu = Menu(m)
    m.add_cascade(menu=drawmenu, label='Drawing')
    drawmenu.add_checkbutton(label='Set Compass Externally', variable=external_var, onvalue=True, offvalue=False, command=reset_external, accelerator='E')
    drawmenu.add_checkbutton(label='Snap to Points', variable=snap_var, onvalue=True, offvalue=False, command=lambda: save_alert(True), accelerator='P')
    drawmenu.add_checkbutton(label='Show Measurements', variable=show_measure_var, onvalue=True, offvalue=False, command=show_measure, accelerator='M')
    root.bind_all('<e>', lambda e: external_var.set(not external_var.get()) or reset_external())
    root.bind_all('<p>', lambda e: snap_var.set(not snap_var.get()) or save_alert(True))
    root.bind_all('<m>', lambda e: show_measure_var.set(not show_measure_var.get()) or show_measure())
    winmenu = Menu(m, name='window')
    m.add_cascade(menu=winmenu, label='Window')
    winmenu.add_command(label='Reset Size', command=lambda: root.geometry('320x355'))
    helpmenu = Menu(m)
    m.add_cascade(menu=helpmenu, label='Help')
    helpmenu.add_command(label='Geometry Lab Help', command=lambda: geometry_text(root))
    # \nSets the compass based on another line and\nallows you to then use the compass to draw\ncircles.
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
    root['menu'] = m
    exec(text)
    c.configure(scrollregion=c.bbox("all"))
    get_points()
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    f.columnconfigure(0, weight=4)
    f.columnconfigure(1, weight=4)
    f.columnconfigure(2, weight=4)
    f.columnconfigure(3, weight=4)
    f.rowconfigure(0, weight=1)
    f2.columnconfigure(0, weight=1)
    f2.rowconfigure(0, weight=1)
    root.mainloop()

if __name__ == '__main__':
    main()