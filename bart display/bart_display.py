import requests
from tkinter import Tk, Canvas, Menu, StringVar, Label, messagebox, Frame, PhotoImage
from tkinter.font import Font, nametofont
from csv import reader
from time import time, localtime
from os import _exit

json = requests.get('https://api.bart.gov/api/etd.aspx?cmd=etd&orig=12th&key=MW9S-E7SL-26DU-VV8V&json=y&plat=1').json()

colors = {'YELLOW': 'YL', 'BLUE': 'BL', 'ORANGE': 'OR', 'GREEN': 'GN', 'RED': 'RD', 'WHITE': '--'}

abbrs = {'Pittsburg/Bay Point': 'Pts/Baypt', 'Dublin/Pleasanton': 'Dbl/Plsntn'}
newlines = {'Pittsburg/Bay Point': 'Pittsburg/\nBay Point', 'Dublin/Pleasanton': 'Dublin/\nPleasanton'}

with open('stations.csv') as f:
    stations = list(reader(f))

def reset_data():
    global json
    json = requests.get(f'https://api.bart.gov/api/etd.aspx?cmd=etd&orig={station.get()}&key=MW9S-E7SL-26DU-VV8V&json=y&plat={plat.get()}').json()
    platvar.set(f'PLATFORM {plat.get()}')
    lowerplat.set(f'Platform {plat.get()}')

def reset_station():
    reset_data()
    plat.set('1')
    platvar.set(f'PLATFORM {plat.get()}')
    lowerplat.set(f'Platform {plat.get()}')
    for i in range(0, 4):
        platm.entryconfigure(i, state='disabled')
    for i, j, k in stations:
        if i == station.get():
            for i in range(0, int(k)):
                platm.entryconfigure(i, state='active')

def display_info():
    for i, j, k in stations:
        if i == station.get():
            s = j
    messagebox.showinfo(message='BART Display', detail=f'Station: {s}\nPlatform: {plat.get()}')

def switch_display():
    t = type.get()
    if t == '2000':
        c['width'] = 184
        c['height'] = 60
    elif t == '2015':
        c['width'] = 210
        c['height'] = 70
    elif t == '2021':
        c['width'] = 300
        c['height'] = 75
    elif t == '1990':
        c['width'] = 180
        c['height'] = 50
    c['background'] = {'2021': '#111111', '1990':'#050505'}.get(t, '#222222')
    f['background'] = {'1990':'#050505'}.get(t, '#111111')
    c.grid(column=0, row=1, sticky='nwes', pady={'1990':(0, 10)}.get(type.get(), (10, 0)), padx=10)
    platl.config(textvariable=platvar if type.get() == '2000' else lowerplat, font=('Helvetica', 8) if type.get() == '2000' else ('Helvetica', 8, 'bold'))
    platl.grid(column=0, row=1, sticky='w' if type.get() == '2000' else 'e', padx=(0, 0 if type.get() == '2000' else 20))
    if t == '1990':
        platl.grid_remove()
        commutel.grid()
    else:
        platl.grid()
        commutel.grid_remove()

def mainloop():
    while True:
        c.delete('all')
        text = ''
        json = requests.get(f'https://api.bart.gov/api/etd.aspx?cmd=etd&orig={station.get()}&key=MW9S-E7SL-26DU-VV8V&json=y&plat={plat.get()}').json()
        leaving = None
        mins = []
        trains = []
        if station.get() == 'frmt' and plat.get() == '3':
            if type.get() == '2000':
                c.create_text(2, 2, text='''Legacy Fleet Memorial
This memorial remembers
the BART Legacy Fleet,
used on BART 1972-2024.''', fill='#ff0800', anchor='nw', font=fixed)
            elif type.get() == '2015':
                c.create_text(2, 2, text='''BART Legacy Fleet Memorial''', fill='#ff4500', anchor='nw', font=('Arial', 15, 'bold'))
                c.create_text(2, 21, text='''This memorial remembers the
BART Legacy Fleet, used on the
BART from 1972 to 2024.''', fill='#ff4500', anchor='nw', font=('Arial', 14, 'normal'))
            elif type.get() == '2021':
                c.create_rectangle(0, 0, 145, 75, fill='#153f64', width=0)
                c.create_rectangle(155, 0, 300, 75, fill='#2271cb', width=0)
                c.create_rectangle(155, 0, 300, 15, fill='#caedfc', width=0)
                c.create_text(73, 37, text='BART Legacy Fleet\nMemorial', font=('Segoe UI', 16), fill='white', justify='center')
                c.create_text(160, 15, text='This memorial remembers the BART Legacy Fleet, used on the BART from 1972 to 2024.', anchor='nw', width=138, font=('Segoe UI', 8, 'normal'), fill='white')
                c.create_text(160, 14, text='BART Memorial', anchor='sw', font=('Segoe UI', 10, 'normal'), fill='#2271cb')
                lt = localtime()
                c.create_text(300, 14, text=f"{lt.tm_hour % 12}:{lt.tm_min} {'pm' if lt.tm_hour >= 12 else 'am'}", anchor='se', font=('Segoe UI', 8, 'normal'))
            root.update_idletasks()
            root.update()
            continue
        for i in json['root']['station'][0]['etd']:
            dest = abbrs.get(i['destination'], i['destination']).upper()
            text += dest
            minutes = []
            for j in range(0, 2):
                if j >= len(i['estimate']):
                    break
                if i['estimate'][j]['minutes'] == 'Leaving':
                    leaving = [i['destination'],json['root']['station'][0]['etd'][0]['estimate'][0]['length'], colors[i["estimate"][0]["color"]], i['estimate'][0]['hexcolor']]
                minutes.append(i['estimate'][j]['minutes'])
                trains.append((i['destination'], i['estimate'][j]['minutes'], i['estimate'][j]['hexcolor'], i['estimate'][j]['length']))
            mins.append(', '.join(minutes) + ' MIN')
            mins.append('')
            space = ' ' * (18-len(dest)-len(','.join(minutes)))
            text += space + ", ".join(minutes) + ' MIN\n'
            text += json['root']['station'][0]['etd'][0]['estimate'][0]['length'] + f'-CAR, {colors[i["estimate"][0]["color"]]} LINE\n'
        if leaving:
            if type.get() == '2021':
                c.create_rectangle(0, 0, 145, 75, fill='#153f64', width=0)
                startx = 73-(int(leaving[1])*7)
                for j in range(0, int(leaving[1])):
                    c.create_rectangle(startx+(j*14), 52, startx+(j*14)+12, 52+5, fill=leaving[3], width=0)
            if int(time()) % 2 == 0:
                # info = {'2000': (92, 23, 60, lfixed, fixed, 'center', '#ff0800'), '2015': (100, 50, 60, lfixed, fixed, '#ff4500')}[type.get()]
                if type.get() == '2000':
                    c.create_text(92, 23, text=newlines.get(leaving[0], leaving[0]).upper(), fill='#ff0800', font=lfixed, justify='center')
                    c.create_text(92, 60, text=f'{leaving[1]}-CAR, {leaving[2]} LINE', fill='#ff0800', anchor='s', font=fixed)
                elif type.get() == '2015':
                    c.create_text(105, 35, text=leaving[0].upper(), fill='#ff4500', font=('Arial', 18, 'bold'), justify='center', anchor='s')
                    c.create_text(105, 35, text=f'{leaving[1]}-CAR, {leaving[2]} LINE', fill='#ff4500', anchor='n', font=('Arial', 17, 'normal'))
                elif type.get() == '2021':
                    c.create_text(73, 37, text=leaving[0], font=('Segoe UI', 16), fill='white')
        else:
            st = text.splitlines()
            dtext = '\n'.join(st[(int(time()) % len(st)//4)*4:(int(time()) % len(st)//4)*4+4])
            dmins = mins[(int(time()) % len(mins)//4)*4:(int(time()) % len(mins)//4)*4+4]
            trains.sort(key=lambda i: int(i[1]))
            dtrains = trains[(int(time()) % len(trains)//2)*2:(int(time()) % len(trains)//2)*2+2]
            if type.get() == '2000':
                c.create_text(2, 2, text=dtext, fill='#ff0800', anchor='nw', font=fixed)
            elif type.get() == '2015':
                t = dtext.splitlines()
                vertical_space = 0
                for i in range(0, len(t)):
                    if i % 2 == 1:
                        c.create_text(2, 2+vertical_space, text=t[i], fill='#ff4500', anchor='nw', font=('Arial', 14, 'normal'))
                        vertical_space += 17
                    else:
                        c.create_text(2, 2+vertical_space, text=t[i].replace(dmins[i], ''), fill='#ff4500', anchor='nw', font=('Arial', 15, 'bold'))
                        c.create_text(208, 2+vertical_space, text=dmins[i], fill='#ff4500', anchor='ne', font=('Arial', 14, 'normal'))
                        vertical_space += 19
            elif type.get() == '2021':
                vertical_space = 18
                c.create_rectangle(0, 0, 145, 75, fill='#153f64', width=0)
                for i in dtrains:
                    c.create_text(2, vertical_space, text=i[0], fill='white', anchor='sw', font=('Segoe UI', 11, 'normal'))
                    c.create_text(2, vertical_space+9, text=i[1], fill='white', anchor='sw', font=('Segoe UI', 9, 'normal'))
                    c.create_text(30, vertical_space+9, text='min', fill='white', anchor='se', font=('Segoe UI', 7, 'normal'))
                    for j in range(0, int(i[3])):
                        c.create_rectangle(2+(j*14), vertical_space+9, 2+(j*14)+12, vertical_space+14, fill=i[2], width=0)
                    vertical_space += 30
                for i in range(0, len(trains)//2):
                    c.create_rectangle(143-i*6, 2, 139-i*6, 6, fill='white' if i == len(trains)//2 - 1 - (int(time()) % len(trains)//2) else '#153f64', outline='white')
        if type.get() == '2021':
            c.create_rectangle(155, 0, 300, 75, fill='#2271cb', width=0)
            c.create_rectangle(155, 0, 300, 15, fill='#caedfc', width=0)
            #Header = #529ac3
            elev = requests.get(f'https://api.bart.gov/api/bsa.aspx?cmd={"elev" if int(time()) % 4 in (1, 2) else "bsa"}&key=MW9S-E7SL-26DU-VV8V&json=y').json()
            c.create_text(160, 15, text=elev['root']['bsa'][0]['description']['#cdata-section'].upper(), anchor='nw', width=138, font=('Segoe UI', 8, 'normal'), fill='white')
            c.create_text(160, 14, text="Elevator Advisory" if int(time()) % 4 in (1, 2) else "BART System Alerts", anchor='sw', font=('Segoe UI', 10, 'normal'), fill='#2271cb')
            lt = localtime()
            c.create_text(300, 14, text=f"{lt.tm_hour % 12}:{lt.tm_min} {'pm' if lt.tm_hour >= 12 else 'am'}", anchor='se', font=('Segoe UI', 8, 'normal'))
        elif type.get() == '1990':
            c.create_image(50, 25, image=bart_logo)
            c.create_text(50, 50, text=f'PLATFORM {plat.get()}', anchor='s', font=('Helvetica', 8, 'bold'), fill='#dddddd')
        root.update_idletasks()
        root.update()

root = Tk()
root.config(bg='#111111')
root.title('BART Display')
f = Frame(root, bg='#111111')
f.grid()
font = nametofont('TkFixedFont').actual()
font['size'] = 13
fixed = Font(**font)
font['size'] = 20
lfixed = Font(**font)
bart_logo = PhotoImage(file='bart.png')

platvar = StringVar(value='PLATFORM 1')
lowerplat = StringVar(value='Platform 1')
c = Canvas(f, bg='#222222', width=184, height=60, bd=0, highlightthickness=0)
c.grid(column=0, row=1, sticky='nwes', pady=(10, 0), padx=10)
platl = Label(root, textvariable=platvar, fg='white', bg='black', font=('Helvetica', 8), padx=0, pady=0)
platl.grid(column=0, row=1, sticky='w', padx=(10, 10))
commutel = Label(f, text='COMMUTER CHANNEL', fg='#dddddd', bg='#050505', font=('Helvetica', 8, 'italic'), padx=0, pady=0)
commutel.grid(column=0, row=0, sticky='e', padx=(0, 10)) ; commutel.grid_remove()
root.resizable(False, False)
station = StringVar(value='12th')
plat = StringVar(value='1')
m = Menu(root)
root['menu'] = m
display = Menu(root)
stationm = Menu(display)
platm = Menu(display)
help = Menu(m)
for i, j, k in stations:
    stationm.add_radiobutton(label=j, command=reset_station, value=i, variable=station)
for i in range(1, 5):
    platm.add_radiobutton(label=f'Platform {i}', command=reset_data, value=str(i), variable=plat, state='disabled' if i == 4 else 'normal')
display.add_cascade(menu=stationm, label='Station')
display.add_cascade(menu=platm, label='Platform')
m.add_cascade(menu=display, label='Display')
typem = Menu(m)
type = StringVar(value='2000')
typem.add_radiobutton(label='1990s CRT Display (Gen 2)', value='1990', variable=type, command=switch_display)
typem.add_radiobutton(label='2000 Daktronics Red Display (Gen 3)', value='2000', variable=type, command=switch_display)
typem.add_radiobutton(label='2015 Daktronics Orange Display (Gen 4)', value='2015', variable=type, command=switch_display)
typem.add_radiobutton(label='2021 Retrofitted Full Color Display (Gen 5)', value='2021', variable=type, command=switch_display)
typem.add_radiobutton(label='1972 Original Lightbox (Gen 1)\nComing soon!', value='1972', variable=type, command=switch_display, state='disabled')
m.add_cascade(menu=typem, label='Type')
m.add_cascade(menu=help, label='Help')
help.add_command(label='Display Info', command=display_info)
root.protocol('WM_DELETE_WINDOW', lambda: _exit(0))
root.after(0, mainloop())