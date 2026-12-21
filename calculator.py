from tkinter import Tk, StringVar, PhotoImage
from tkinter.ttk import Frame, Label, Notebook, Button, Entry
from math import sin, cos, tan, asin, acos, atan, sinh, cosh, tanh, asinh, acosh, atanh, log10, pi, floor, ceil, factorial, e
keys = (('AC', '+/-', '%', '+'),
tuple('789−'),
tuple('456×'),
tuple('123÷'))
shorts = (('Shift-Delete', 'Shift-hyphen', '%', 'Shift-equal'),
tuple('789') + ('hyphen',),
tuple('456') + ('Shift-8',),
tuple('123') + ('slash',))
form_keys = (('AC', '.', '%', '+'),
tuple('789−'),
tuple('456×'),
tuple('123÷'))
sci_keys = (('sin', 'cos', 'tan', 'log10'),
('asin', 'acos', 'atan', 'π'),
('sinh', 'cosh', 'tanh', 'e'),
('asinh', 'acosh', 'atanh', '^'),
('floor', 'ceil', 'y√x', 'x!'))
opertype = ''
num1, num2 = '', ''
error_codes = ('Can\'t divide by 0', 'Math error', 'Syntax error')

def solve(num_1, num_2, opertype):
    global num1, num2
    num1, num2 = num_1, num_2
    n1, n2 = float(num2), float(num1)
    opertype = {'÷':'/(','×':'*(','−':'-(','+':'+(','^':'**(', 'y√x': '**(1/'}[opertype]
    try:
        num1 = eval(f'({n1}){opertype}{n2})')
        num2 = ''
        set_display(eval(f'({n1}){opertype}{n2})'))
    except ZeroDivisionError:
        set_error('Can\'t divide by 0')
    display_image.blank()

def solve_formula(num_1, num_2, opertype):
    global num1, num2
    num1, num2 = num_1, num_2
    try:
        num1 = eval(expression.get())
        num2 = ''
        set_display(eval(expression.get()))
    except ZeroDivisionError:
        set_error('Can\'t divide by 0')
    except ValueError:
        set_error('Math error')
    except SyntaxError:
        set_error('Syntax error')
    except NameError:
        set_error('Syntax error')
    display_image.blank()

def get_π(num1):
    return pi

def get_e(num):
    return e

π = pi

def respond(key):
    global num1, num2, opertype
    # if display.get() in error_codes:
    #     set_display('')
    try:
        if key == 'AC':
            num1 = ''
            num2 = ''
            display_image.blank()
        elif key == '%':
            num1 = str(float(num1) / 100)
        elif key == '+/-':
            num1 = str(-(float(num1)))
        elif key in '+−×÷':
            opertype = key
            num1, num2 = '', (num1 if num1 != '' else 0)
            display_image.configure(file='calculator_' + {'+': 'plus', '−': 'minus', '×': 'multiply', '÷': 'divide'}[key] + '.png')
        elif key == '.':
            if '.' not in num1:
                num1 += '.'
        else:
            num1 += key
    except:
        pass
    set_display(num1)
    

def respond_scientific(func):
    global num1, num2, opertype
    try:
        n1 = float(num1)
    except ValueError:
        n1 = 0
    try:
        if func in ('^', 'y√x'):
            opertype = func
            num1, num2 = '', (num1 if num1 != '' else 0)
            display_image.configure(file='calculator_' + {'^': 'exponent', 'y√x': 'radical'}[func] + '.png')
        elif func == 'x!':
            num1 = factorial(int(n1))
        else:
            num1 = (func(n1))
    except ValueError:
        set_error('Math error')
    else:
        set_display(num1)

def respond_formula(func):
    global num1, num2, opertype
    try:
        if func == 'x!':
            expression.insert(expression.index('insert'), 'factorial()')
        elif func in ('sin', 'cos', 'tan', 'log10', 'asin', 'acos', 'atan', 'sinh', 'cosh', 'tanh', 'asinh', 'acosh', 'atanh', 'floor', 'ceil'):
            expression.insert(expression.index('insert'), func + '()')
        elif func == '+/-':
            expression.insert(expression.index('insert'), '-')
        elif func == 'AC':
            num1 = ''
            num2 = ''
            expression.delete('0', 'end')
        elif func == 'delete':
            if expression.get():
                expression.delete(len(expression.get())-1, 'end')
        elif func in {'÷':'/','×':'*','−':'-','+':'+','^':'**', 'y√x': '**(1/)'}.keys():
            expression.insert(expression.index('insert'), {'÷':'/','×':'*','−':'-','+':'+','^':'**', 'y√x': '**(1/)'}[func])
        else:
            expression.insert(expression.index('insert'), str(func))
    except ValueError:
        set_error('Math error')
    else:
        set_display(num1)
    expression.focus()

def set_display(text):
    display.set(text)
    for i in normal.grid_slaves() + scientific.grid_slaves() + formula.grid_slaves():
        if i.cget('textvariable') == 'PY_VAR0':
            i.lift()

def set_error(text):
    error.set(text)
    for i in normal.grid_slaves() + scientific.grid_slaves() + formula.grid_slaves():
        if i.cget('textvariable') == 'PY_VAR1':
            i.lift()

root = Tk()
root.title('Calculator')
f = Frame(root)
f.grid(sticky='nwes')
n = Notebook(f)
n.grid(sticky='nwes')
normal = Frame(n)
n.add(normal, text='Normal')
scientific = Frame(n)
n.add(scientific, text='Scientific')
formula = Frame(n)
n.add(formula, text='Formula Entry')
display = StringVar()
error = StringVar()

display_image = PhotoImage(file='calculator_multiply.png')
error_image = PhotoImage(file='calculator_error.png')
display_image.blank()
Label(normal, textvariable=display, image=display_image, compound='left').grid(column=1, row=0, columnspan=4, sticky='ew')
Label(normal, textvariable=error, image=error_image, compound='left', foreground='red').grid(column=1, row=0, columnspan=4, sticky='ew')
for y, i in enumerate(keys, start=1):
    for x, j in enumerate(i, start=1):
        Button(normal, text=j, width=2, command=lambda key=j:respond(key)).grid(column=x, row=y)
        # print(shorts[y-1][x-1], j)
        # if shorts[y-1][x-1] in '0123456789':
        #     root.bind(f'<KeyPress-{shorts[y-1][x-1]}>', lambda key=j: respond(key))
        # else:
        #     root.bind(f'<{shorts[y-1][x-1]}>', lambda key=j: respond(key))
Button(normal, text='0', width=2, command=lambda : respond('0')).grid(column=1, row=5)
Button(normal, text='=', width=2, command=lambda: solve(num1, num2, opertype)).grid(column=2, row=5, columnspan=2)
Button(normal, text='.', width=2, command=lambda : respond('.')).grid(column=4, row=5)
Label(normal, width=14).grid(column=0, row=1)
Label(scientific, textvariable=display, image=display_image, compound='left').grid(column=0, row=0, columnspan=8, sticky='ew')
Label(scientific, textvariable=error, image=error_image, compound='left', foreground='red').grid(column=0, row=0, columnspan=8, sticky='ew')
Label(formula, textvariable=display, compound='left').grid(column=0, row=0, columnspan=8, sticky='ew')
Label(formula, textvariable=error, image=error_image, compound='left', foreground='red').grid(column=0, row=0, columnspan=8, sticky='ew')
expression = Entry(formula)
expression.grid(column=0, row=1, columnspan=7, sticky='ew')
Button(formula, text='delete', width=2, command=lambda : respond_formula('delete')).grid(column=7, row=1)
for y, i in enumerate(keys, start=1):
    for x, j in enumerate(i):
        Button(scientific, text=j, width=2, command=lambda key=j:respond(key)).grid(column=x, row=y)
for y, i in enumerate(form_keys, start=1):
    for x, j in enumerate(i):
        Button(formula, text=j, width=2, command=lambda key=j:respond_formula(key)).grid(column=x, row=y+1)
Button(scientific, text='0', width=2, command=lambda : respond('0')).grid(column=0, row=5)
Button(scientific, text='=', width=2, command=lambda: solve(num1, num2, opertype)).grid(column=1, row=5, columnspan=2)
Button(scientific, text='.', width=2, command=lambda : respond('.')).grid(column=3, row=5)
Button(formula, text='0', width=2, command=lambda : respond_formula('0')).grid(column=0, row=6)
Button(formula, text='=', width=2, command=lambda: solve_formula(num1, num2, opertype)).grid(column=1, row=6)
Button(formula, text='(', width=2, command=lambda: respond_formula('(')).grid(column=2, row=6)
Button(formula, text=')', width=2, command=lambda: respond_formula(')')).grid(column=3, row=6)
for y, i in enumerate(sci_keys, start=1):
    for x, j in enumerate(i, start=4):
        if j in ('x!', 'y√x', '^'):
            Button(scientific, text=j, width=3, command=lambda key=j:respond_scientific(key)).grid(column=x, row=y)
            Button(formula, text=j, width=3, command=lambda key=j:respond_formula(key)).grid(column=x, row=y+1)
        elif j in ('e', 'π'):
            Button(scientific, text=j, width=3, command=lambda key=j:respond_scientific(eval('get_' + key))).grid(column=x, row=y)
            Button(formula, text=j, width=3, command=lambda key=j:respond_formula(key)).grid(column=x, row=y+1)
        else:
            Button(scientific, text=j, width=3, command=lambda key=j:respond_scientific(eval(key))).grid(column=x, row=y)
            Button(formula, text=j, width=3, command=lambda key=j:respond_formula(key)).grid(column=x, row=y+1)
n.bind('<<NotebookTabChanged>>', lambda e: expression.focus())
set_display('')
root.mainloop()