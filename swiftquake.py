from tkinter import Tk, StringVar, messagebox, Listbox
from tkinter.ttk import Frame, Label, Button, Entry, Scrollbar
from webbrowser import open as open_web
from csv import reader

def show_frame(frame):
    for i in (start, code, menu):
        if frame == i:
            i.grid()
        else:
            i.grid_remove()

def launch_project():
    show_frame(code)
    b.config(command=launch)
    password.set('')

def launch():
    if password.get() == 'shakeitoff2023':
        open_web('https://youtu.be/dRdEr0oQILE?si=dH6Cu6S7-RB5o5HH')
        #messagebox.showinfo(message='Project Swiftquake will launch in a browser window.')
        messagebox.showinfo(message='UPDATE 10/26/2026', detail='@toddrichert\'s video was removed due to a copyright removal request by Universal Music Group.')
        show_frame(start)
    else:
        messagebox.showwarning(message='Invalid password')
        password.set('')

def view_menu():
    show_frame(code)
    b.config(command=view)
    password.set('')

def view():
    if password.get() == 'shakeitoff2023':
        show_frame(menu)
    else:
        messagebox.showwarning(message='Invalid password')
        password.set('')

def view_help():
    show_frame(code)
    b.config(command=help)
    password.set('')

def help():
    if password.get() == 'shakeitoff2023':
        messagebox.showinfo(message='''This is Project Swiftquake.
The Eras Tour videos were designed by @toddrichert,
and the songs list and information were designed
by @Jax1989TV. Watch toddrichert on YouTube.''')
        show_frame(start)
    else:
        messagebox.showwarning(message='Invalid password')
        password.set('')

def to_seconds(time):
    time = time.split(':')
    return int(time[0])*3600+int(time[1])*60+int(time[2])

def run_song(e):
    item = tuple(songlist.curselection())[0]
    open_web(f'https://youtu.be/dRdEr0oQILE?si=f0Qe6FU9mPtqunPI&t={to_seconds(songs[item][0])}')
    # messagebox.showinfo(message='Your selected song will launch in a browser window.')
    messagebox.showinfo(message='UPDATE 10/26/2026', detail='@toddrichert\'s video was removed due to a copyright removal request by Universal Music Group.')

def view_info(e):
    item = tuple(infolist.curselection())[0]
    try:
        messagebox.showinfo(message=songs[(10, 38, 39)[item]][2])
    except IndexError:
        pass

root = Tk()
root.title('Project Swiftquake')
start = Frame(root)
start.grid(sticky='nwes')
Button(start, text='🚀 Launch Project Swiftquake', command=launch_project).grid(column=0, row=0)
Button(start, text='📋 View Songs List', command=view_menu).grid(column=0, row=1)
Button(start, text='ℹ️ Help', command=view_help).grid(column=0, row=2)
code = Frame(root)
code.grid(sticky='nwes')
Label(code, text='Enter password:').grid(column=0, row=0, columnspan=2)
password = StringVar()
Entry(code, textvariable=password, show='•').grid(column=0, row=1, columnspan=2)
Button(code, text='Back', command=lambda: show_frame(start)).grid(column=0, row=2)
b = Button(code, text='Continue', default='active')
b.grid(column=1, row=2)
menu = Frame(root)
menu.grid(sticky='nwes')
with open('swiftsongs.csv') as f:
    songs = list(reader(f))
songlist = Listbox(menu, highlightthickness=0, width=30, height=20, background='gray90')
songlist.grid(column=0, row=0)
songlist.bind('<<ListboxSelect>>', lambda e: open_web(f'https://youtu.be/dRdEr0oQILE?si=f0Qe6FU9mPtqunPI&t={to_seconds(songs[tuple(songlist.curselection())[0]][0])}'))
infolist = Listbox(menu, highlightthickness=0, width=30, height=3, background='gray90')
infolist.grid(column=0, row=2)
infolist.bind('<<ListboxSelect>>', view_info)
Label(menu, text='Click the following songs for more information:').grid(column=0, row=1)
Button(menu, text='Back', command=lambda:show_frame(start)).grid(column=0, row=3)
s = Scrollbar(menu, command=songlist.yview, orient='vertical')
s.grid(column=1, row=0, sticky='ns')
songlist['yscrollcommand'] = s.set
for i in songs:
    songlist.insert('end', i[1])
    if len(i) == 3:
        infolist.insert('end', i[1])
root.update()
show_frame(start)
root.mainloop()