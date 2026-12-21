from tkinter import filedialog, messagebox, Text, Tk, Toplevel, StringVar, FALSE, Menu, Listbox, RIGHT
from tkinter.ttk import Frame, Button, Label, Notebook, Style, Entry, Scrollbar, LabelFrame, Menubutton
import os
import idepkg as id
from PIL import Image, ImageTk

def launch():
    try:
        exec(inp.get(1.0, 'end'))
    except Exception as e:
        messagebox.showinfo(message=f'{type(e).__name__}: {str(e)}', icon='warning')

def launch_file():
    name=filedialog.askopenfilename()
    if name == '':
        return
    with open(name) as f:
        text = f.read()
    try:
        exec(text)
    except Exception as e:
        messagebox.showinfo(message=f'{type(e).__name__}: {str(e)}', icon='warning')
        
def print(*values, sep=' ', end='\n', file='', flush=False):
    output['state'] = 'normal'
    output.insert('end', sep.join(values) + end)
    output['state'] = 'disabled'

def input(prompt=''):
    global out
    print(prompt, end='')
    out = ''
    output['state'] = 'normal'
    output.bind('<Return>', lambda evt: id.calc_return(prompt, output))
    return out

def setfolder():
    folder_name = filedialog.askdirectory()
    if folder_name == None:
        return
    folder.set(folder_name)
    files.set(os.listdir(folder.get()))

def configure_mode(s):
    style.theme_use(s)


def open_editdialog(filename, win):
    win.deiconify()
    if filename.endswith('.jpeg')\
    or filename.endswith('.png')\
    or filename.endswith('.gif'):
        img = ImageTk.PhotoImage(Image.open(filename))
        wininp.image_create('sel.first', image=img)
    else:
        id.open_file(wininp, filename)

def open_editor(filename):
    n.select('Editor')
    id.open_file(inp, filename)

def ask_open_editdialog(win):
    open_editdialog(filedialog.askopenfilename(), win)

def text_editdialog(text):
    win.deiconify()
    wininp.insert('1.0', text)

def show_buttons(e):
    b2.grid_remove()
    b1.grid_remove()
    f = os.listdir(folder.get())[listb.curselection()[0]]
    selfile.set(f)
    filen, filee = f.split('.')
    if filee in ['py', 'txt', 'csv', 'md', 'jpeg', 'png', 'bmp', 'blp', 'dds', 'eps', 'gif', 'icns', 'ico', 'msp', 'pcx', 'png', 'ppm', 'sgi', 'tga', 'tiff', 'webp', 'xbm']:
        b2.grid()
    if filee in ['py', 'txt', 'csv', 'md']:
        b1.grid()

def open_find():
    find = LabelFrame(editor, text='Find')
    find.grid(column=0, row=1, columnspan=7, sticky='ew')
    Entry(find, width=30).grid(column=0, row=0, sticky='ew')
    Menubutton(find, text='Options...').grid(column=1, row=0)
    Button(find, text='Find Above').grid(column=2, row=0)
    Button(find, text='Find Below').grid(column=3, row=0)

def main():
    global win, wininp, shell_entry, entlbl, terminal_entry, output, inp, shell, editor, root, folder, files, listb, selfile, n, b1, b2, style
    root = Tk()
    root.title('Editor')
    f = Frame(root)
    f.grid(sticky='nwes')
    win = Toplevel(root)
    root.option_add('*tearoff', FALSE)
    menubar = Menu(root)
    root['menu'] = menubar
    menu_file = Menu(menubar)
    menu_file.add_command(label='Create', command=lambda: inp.delete(1.0, 'end'), accelerator='Command-N')
    menu_file.add_command(label='Open', command=lambda:id.ask_open_file(inp), accelerator='Command-O')
    menu_file.add_command(label='Save', command=lambda:id.save_file(inp), accelerator='Command-S')
    menu_file.add_separator()
    menu_file.add_command(label='Create in EasyEdit', command=win.deiconify)
    menu_file.add_command(label='Open Current File in EasyEdit', command=lambda: text_editdialog(inp.get(1.0, 'end')))
    menu_file.add_command(label='Open in EasyEdit', command=lambda: ask_open_editdialog(win))
    menubar.add_cascade(menu=menu_file, label='File')
    menu_edit = Menu(menubar)
    menu_edit.add_command(label='Cut', command=lambda:root.focus_get().event_generate('<<Cut>>'), accelerator='Command-X')
    menu_edit.add_command(label='Copy', command=lambda:root.focus_get().event_generate('<<Copy>>'), accelerator='Command-C')
    menu_edit.add_command(label='Paste', command=lambda:root.focus_get().event_generate('<<Paste>>'), accelerator='Command-V')
    menu_edit.add_command(label='Find', command=open_find, accelerator='Command-F')
    menu_edit.add_command(label='Undo', command=lambda:root.focus_get().event_generate('<<Undo>>'), accelerator='Command-Z')
    menu_edit.add_command(label='Redo', command=lambda:root.focus_get().event_generate('<<Redo>>'), accelerator='Shift-Command-Z')
    menubar.add_cascade(menu=menu_edit, label='Edit')
    win.withdraw()
    wininp = Text(win, width=80, height=50, wrap='none')
    wininp.grid(column=0, row=0)
    wininp_yscroller = Scrollbar(win, command=wininp.xview, orient='horizontal')
    wininp_yscroller.grid(column=0, row=1, sticky='ew')
    wininp.config(yscrollcommand = wininp_yscroller.set)
    menubar2 = Menu(win)
    win['menu'] = menubar2
    menu_file2 = Menu(menubar2)
    menu_file2.add_command(label='Create', command=lambda: inp.delete(1.0, 'end'), accelerator='Command-N')
    menu_file2.add_command(label='Open', command=lambda:id.ask_open_file(wininp), accelerator='Command-O')
    menu_file2.add_command(label='Save', command=lambda:id.save_file(wininp), accelerator='Command-S')
    menu_file2.add_command(label='Close Window', command=win.withdraw)
    menubar2.add_cascade(menu=menu_file2, label='File')
    menu_edit2 = Menu(menubar2)
    menu_edit2.add_command(label='Cut', command=lambda:win.focus_get().event_generate('<<Cut>>'), accelerator='Command-X')
    menu_edit2.add_command(label='Copy', command=lambda:win.focus_get().event_generate('<<Copy>>'), accelerator='Command-C')
    menu_edit2.add_command(label='Paste', command=lambda:win.focus_get().event_generate('<<Paste>>'), accelerator='Command-V')
    menu_edit2.add_command(label='Undo', command=lambda:win.focus_get().event_generate('<<Undo>>'), accelerator='Command-Z')
    menu_edit2.add_command(label='Redo', command=lambda:win.focus_get().event_generate('<<Redo>>'), accelerator='Shift-Command-Z')
    menubar2.add_cascade(menu=menu_edit2, label='Edit')
    menu_run = Menu(menubar)
    menu_run.add_command(label='Run', command=launch)
    menu_run.add_command(label='Run File', command=launch_file)
    menubar.add_cascade(menu=menu_run, label='Run')
    menu_settings = Menu(menubar)
    style = Style()
    theme_menu = Menu(menu_settings)
    for i in style.theme_names():
        theme_menu.add_command(label=i, command=lambda i=i: style.theme_use(i))
    menu_settings.add_cascade(menu=theme_menu, label='Themes')
    menubar.add_cascade(menu=menu_settings, label='Settings')
    n = Notebook(f)
    editor = Frame(n)
    shell = Frame(n)
    n.add(editor, text='Editor')
    n.add(shell, text='Python Shell')
    n.pack()
    Button(editor, text='+ Create', command=lambda: inp.delete(1.0, 'end')).grid(column=0, row=0)
    Button(editor, text='⇧ Open', command=lambda:id.ask_open_file(inp)).grid(column=1, row=0)
    Button(editor, text='⇩ Save', command=lambda:id.save_file(inp)).grid(column=2, row=0)
    Button(editor, text='⏵ Run', command=launch).grid(column=3, row=0)
    Button(editor, text='⏵ Run File', command=launch_file).grid(column=4, row=0)
    inp = Text(editor, width=40, height=50, wrap='none')
    inp.grid(column=0, row=2, columnspan=3)
    # inp_yscroller = Scrollbar(editor, command=inp.xview, orient='horizontal')
    # inp_yscroller.grid(column=0, row=2, sticky='ew', columnspan=3, rowspan=2)
    # inp.config(yscrollcommand = inp_yscroller.set)
    output = Text(editor, width=40, height=50, state='disabled')
    # output_yscroller = Scrollbar(editor, command=output.xview, orient='horizontal')
    # output_yscroller.grid(column=3, row=2, sticky='ew', columnspan=3, rowspan=2)
    # output.config(yscrollcommand = output_yscroller.set)
    output.tag_configure('right', justify=RIGHT)
    output.grid(column=3, row=2, columnspan=3)

    entlbl = Label(f, text='Enter commands for terminal')
    entlbl.pack()
    terminal_var = StringVar()
    terminal_entry = Entry(f, textvariable=terminal_var, width=60)
    terminal_entry.pack()
    terminal_entry.bind('<Return>', lambda evt:id.run_terminal(terminal_var, terminal_entry))

    shell_entry = Text(shell, width=80, height=50, bg='white', fg='black')
    shell_entry.pack()
    shell_entry.tag_configure('prompt', foreground='green')
    shell_entry.tag_configure('output', foreground='red')
    shell_entry.insert('end', '>>> ', ('prompt',))
    shell_entry.bind('<Return>', lambda e:id.on_return(shell_entry))

    file_manager = Frame(f)
    file_manager_labels = []
    n.add(file_manager, text='File Manager')
    folder = StringVar(value=os.getcwd())
    l = Label(file_manager, textvariable=folder)
    l.grid(column=0, row=0, columnspan=2, sticky='w')
    file_manager_labels.append(l)
    Button(file_manager, text='Change Directory', command=setfolder).grid(column=0, row=1)
    files = StringVar(value=os.listdir(folder.get()))
    listb = Listbox(file_manager, listvariable=files, height=40, width=30)
    listb.grid(column=0, row=2, rowspan=4)
    selfile = StringVar()
    l = Label(file_manager, textvariable=selfile)
    l.grid(column=1, row=2)
    file_manager_labels.append(l)
    listb.bind('<<ListboxSelect>>', show_buttons)
    b1 = Button(file_manager, text='Open in editor', command=lambda: open_editor(os.listdir(folder.get())[listb.curselection()[0]]))
    b2 = Button(file_manager, text='Open in EasyEdit', command=lambda: open_editdialog(os.listdir(folder.get())[listb.curselection()[0]], win))
    b1.grid(column=1, row=3, sticky='n')
    b2.grid(column=1, row=4, sticky='n')
    b1.grid_remove()
    b2.grid_remove()
    Button(file_manager, text='Open in default application', command=lambda : os.system('open ' + os.listdir(folder.get())[listb.curselection()[0]])).grid(column=1, row=5)

    root.mainloop()

if __name__ == '__main__':
    main()