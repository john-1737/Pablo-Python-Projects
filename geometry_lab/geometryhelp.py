from tkinter import Text, Toplevel, PhotoImage, Menu
from tkinter.font import Font, nametofont
from tkinter.ttk import Frame, Menubutton, Scrollbar

def add_heading(text):
    contents.append((text.strip(), t.index('end')))
    t.insert('end', text, ('title2'))

def geometry_text(root):
    global t, contents
    win = Toplevel(root)
    win.title('Geometry Lab Help')
    win.geometry('740x415')
    f = Frame(win)
    f.grid(sticky='nwes')
    contents = []
    straightedge_picture = PhotoImage(file='straightedge.png')
    compass_picture = PhotoImage(file='compass.png')
    eraser_picture = PhotoImage(file='eraser.png')
    point_picture = PhotoImage(file='point.png')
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
    t.insert('end', 'Geometry Lab Help', ('title'))
    add_heading('\n\nAbout Geometry Lab')
    t.insert('end', '\n\nGeometry Lab is an app where students and adults can construct with a straightedge and compass.')
    add_heading('\n\nGeometry Lab Tools')
    t.insert('end', '\n\nThere are 4 tools in Geometry Lab, and they are as follows:\n')
    t.insert('end', 'Straightedge: Draw straight lines given both endpoints.\n')
    t.insert('end', 'Compass: Draw circles given the center and a point on the exterior.\n')
    t.insert('end', 'Point: Add points, to snap or to take notes.\n')
    t.insert('end', 'Eraser: Click on shapes to erase them.')
    t.insert('end', '\n\nWhen using the straightedge and compass tools, drag from the first point to the second.')
    add_heading('\n\nGeometry Lab Configurations')
    t.insert('end', '\n\nThere are 3 configurations in the Drawing menu, and they are as follows:\n')
    t.insert('end', 'Set Compass Externally: Sets the compass based on an external line (drawn by right-clicking and dragging) and then allows you to draw circles with that radius by clicking the screen in compass mode.\n')
    t.insert('end', 'Snap to Points: Snaps lines drawn to points drawn. This configuration does not change how points can be placed.\n')
    t.insert('end', 'Show Measurements: Shows measurements for lines and compass lengths.\n')
    t.insert('end', 'Showing measurements is not allowed in most math classes.\n')
    t.insert('end', '\n\nAdditionally, you can access these features by pressing the E, P, and M keys, which access the configurations in the order shown.')
    add_heading('\n\nOpening And Saving Files')
    t.insert('end', '\n\nThere are 3 configurations in the Drawing menu, and they are as follows:\n')
    t.insert('end', 'New: Creates a new file.\n')
    t.insert('end', 'Open: Opens a selected file.\n')
    t.insert('end', 'Save: Saves the file, or opens a save dialog if the file has not yet been saved.\n')
    t.insert('end', 'Save As: Opens a save dialog to save the file.')
    t.insert('end', '\n\nGeometry Lab files are saved as Python commands in text files, specifically commands for Tkinter\'s Canvas.')
    t.insert('end', '\n\nIt is not recommended to modify Geometry Lab files outside of Geometry Lab.')
    add_heading('\n\nThemes')
    t.insert('end', '\n\nYou can change how the UI and canvas look in the Themes menu, located within the app menu.')
    t.insert('end', '\n\nInside the Themes menu, there are two menus, UI Themes and Canvas Themes.')
    t.insert('end', '\nUI Themes allow you to modify how the UI looks by selecting a set of themes, chosen by your operating system.')
    t.insert('end', '\nCanvas Themes allow you to modify how the drawing canvas looks by selecting the following themes:\n')
    t.insert('end', 'Light: The default white theme.\n')
    t.insert('end', 'Dark: A black theme.\n')
    t.insert('end', 'System: A theme to blend in with the rest of the UI.')
    t.insert('end', '\n\nThe first theme in the themes menus is usually the default theme.')
    # t.image_create('10.0', image=straightedge_picture)
    # t.image_create('11.0', image=compass_picture)
    # t.image_create('12.0', image=point_picture)
    # t.image_create('13.0', image=eraser_picture)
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
