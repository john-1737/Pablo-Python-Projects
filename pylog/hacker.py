from tkinter import Tk, StringVar, Toplevel
from tkinter.ttk import Frame, Entry, Label, Button
from csv import reader

def update_password(*args):
    password.set(accounts.get(username.get(), f'The account {username.get()} does not exist.'))

def see_all():
    with open('accounts.csv', 'r') as f:
        text = f.read()
    win = Toplevel(root)
    win.title('All data')
    Label(win, text=text.replace(',', ': ')).grid(sticky='nwes')

with open('accounts.csv', 'r') as f:
    accounts_list = list(reader(f))

accounts = {}
for i in accounts_list:
    accounts[i[0]] = f'The password for {i[0]} is:\n{i[1]}'

root = Tk()
root.title('PyLog Password Hacker')
f = Frame(root)
f.grid(sticky='nwes')
Label(f, text='Enter a username to view its password:').grid(column=0, row=0)
username = StringVar()
username.trace_add('write', update_password)
password = StringVar(value='The account  does not exist.')
Entry(f, textvariable=username).grid(column=0, row=1)
Label(f, textvariable=password).grid(column=0, row=2)
Button(f, text='See all data', command=see_all).grid(column=0, row=3)
root.mainloop()